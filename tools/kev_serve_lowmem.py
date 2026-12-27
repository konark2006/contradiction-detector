"""Usage (from the kev repo): uv run --extra serve python <this file> --run jaredpalmer/kev-4b --port 8009
Start the Kev server with a low-memory LoRA merge: each adapted weight is merged (same arithmetic as
kev.mlx_model.merge_lora: W + (B @ A) * alpha / r in fp32 on the CPU, rounded once) and swapped into the model at once,
so the old copy is freed before the next one is built. Kev's own merge holds all merged tensors at once (15.9 GB peak)."""
import json, runpy, sys
from pathlib import Path
import mlx.core as mx
from mlx.utils import tree_flatten
import os
import kev.mlx_model as km
from mlx_lm.utils import load_model

# Merged weights are saved once and read back on later starts (no base read + merge): ~8.4 GB on disk
CACHE = Path(os.environ.get("KEV_MERGED", Path.home() / ".cache" / "kev-merged" / "kev-4b-merged.safetensors"))
_from_cache = []

def load_base_cached(base_dir):
    if CACHE.exists():
        lm = load_model(Path(base_dir), lazy=True)[0]          # architecture only; base weights never read
        lm.load_weights(list(mx.load(str(CACHE)).items()), strict=False)
        mx.eval(lm.parameters())
        _from_cache.append(1)
        print(f"kev: merged weights read from {CACHE}, peak {mx.get_peak_memory()/1e9:.2f} GB", flush=True)
        return lm
    return _orig_load_base(base_dir)

_orig_load_base = km.load_base
km.load_base = load_base_cached

def merge_lora_lowmem(lm, adapter_dir, scale=1.0):
    if _from_cache:
        return 0
    adapter_dir = Path(adapter_dir)
    cfg = json.loads((adapter_dir / "adapter_config.json").read_text(encoding="utf-8"))
    if cfg.get("trainable_token_indices"):
        raise ValueError("trained token embeddings not supported on MLX")
    alpha = cfg["lora_alpha"] / (cfg["r"] ** 0.5 if cfg.get("use_rslora") else cfg["r"])
    weights = mx.load(str(adapter_dir / "adapter_model.safetensors"))
    params = dict(tree_flatten(lm.parameters()))
    n = 0
    with mx.stream(mx.cpu):
        for name in [k for k in weights if k.endswith(".lora_A.weight")]:
            stem = name[: -len(".lora_A.weight")]
            target = stem.replace("base_model.model.", "language_model.model.", 1) + ".weight"
            base = params.pop(target)
            delta = (weights[stem + ".lora_B.weight"].astype(mx.float32) @ weights[name].astype(mx.float32)) * (alpha * scale)
            new = (base.astype(mx.float32) + delta).astype(base.dtype)
            mx.eval(new)
            lm.load_weights([(target, new)], strict=False)
            del base, delta, new
            n += 1
            if n % 16 == 0:
                mx.clear_cache()
    del params, weights
    mx.clear_cache()
    print(f"low-memory merge: {n} tensors, peak {mx.get_peak_memory()/1e9:.2f} GB", flush=True)
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    tmp = CACHE.with_suffix(".partial.safetensors")
    mx.save_safetensors(str(tmp), dict(tree_flatten(lm.parameters())))
    tmp.rename(CACHE)
    print(f"kev: merged weights saved to {CACHE} (later starts read them directly)", flush=True)
    return n

km.merge_lora = merge_lora_lowmem
sys.argv = ["kev.serve"] + sys.argv[1:]
runpy.run_module("kev.serve", run_name="__main__")
