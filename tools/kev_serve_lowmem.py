"""Start the Kev decision-model server with less memory, and much faster after the first time.

Kev = a base model + a LoRA adapter (small extra weights) that must be merged in before use.
Kev's own merge builds all merged weights at once (15.9 GB peak, too much for a 16 GB Mac). Here:
  - the first start merges one weight at a time (same arithmetic: W + (B @ A) * alpha / r in fp32 on the CPU)
    and swaps it into the model at once, so the old copy is freed (8.8 GB peak); then saves the merged weights
    (~8.4 GB, ~/.cache/kev-merged/kev-4b-merged.safetensors)
  - later starts read the saved merged weights directly: ~5 s instead of ~2 min, the same answers
Usage (from the kev repository folder):
  uv run --extra serve python <this file> --run jaredpalmer/kev-4b --port 8009
"""
import json
import os
import runpy
import sys
from pathlib import Path

import kev.mlx_model as kev_model
import mlx.core as mx
from mlx.utils import tree_flatten
from mlx_lm.utils import load_model

CACHE = Path(os.environ.get("KEV_MERGED", Path.home() / ".cache" / "kev-merged" / "kev-4b-merged.safetensors"))
original_load_base = kev_model.load_base
loaded_from_cache = []      # becomes [True] when the saved merged weights were used


def load_base_cached(base_dir):
    """Replaces kev's load_base: use the saved merged weights if they exist."""
    if not CACHE.exists():
        return original_load_base(base_dir)
    model = load_model(Path(base_dir), lazy=True)[0]          # the architecture only; the base weights are not read
    model.load_weights(list(mx.load(str(CACHE)).items()), strict=False)
    mx.eval(model.parameters())
    loaded_from_cache.append(True)
    print(f"kev: merged weights read from {CACHE}, peak {mx.get_peak_memory() / 1e9:.2f} GB", flush=True)
    return model


def merge_lora_lowmem(model, adapter_dir, scale=1.0):
    """Replaces kev's merge_lora: merge one weight at a time, then save the result for the next start."""
    if loaded_from_cache:
        return 0                                                # already merged
    adapter_dir = Path(adapter_dir)
    config = json.loads((adapter_dir / "adapter_config.json").read_text(encoding="utf-8"))
    if config.get("trainable_token_indices"):
        raise ValueError("trained token embeddings not supported on MLX")
    rank = config["r"] ** 0.5 if config.get("use_rslora") else config["r"]
    alpha = config["lora_alpha"] / rank
    adapter = mx.load(str(adapter_dir / "adapter_model.safetensors"))
    params = dict(tree_flatten(model.parameters()))
    merged = 0
    with mx.stream(mx.cpu):
        for name_a in [k for k in adapter if k.endswith(".lora_A.weight")]:
            stem = name_a[: -len(".lora_A.weight")]
            target = stem.replace("base_model.model.", "language_model.model.", 1) + ".weight"
            base = params.pop(target)
            lora_a = adapter[name_a].astype(mx.float32)
            lora_b = adapter[stem + ".lora_B.weight"].astype(mx.float32)
            delta = (lora_b @ lora_a) * (alpha * scale)
            new = (base.astype(mx.float32) + delta).astype(base.dtype)
            mx.eval(new)
            model.load_weights([(target, new)], strict=False)  # the old weight is freed here
            del base, lora_a, lora_b, delta, new
            merged += 1
            if merged % 16 == 0:
                mx.clear_cache()
    del params, adapter
    mx.clear_cache()
    print(f"low-memory merge: {merged} tensors, peak {mx.get_peak_memory() / 1e9:.2f} GB", flush=True)
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    partial = CACHE.with_suffix(".partial.safetensors")         # renamed only when complete
    mx.save_safetensors(str(partial), dict(tree_flatten(model.parameters())))
    partial.rename(CACHE)
    print(f"kev: merged weights saved to {CACHE} (later starts read them directly)", flush=True)
    return merged


kev_model.load_base = load_base_cached
kev_model.merge_lora = merge_lora_lowmem
sys.argv = ["kev.serve"] + sys.argv[1:]
runpy.run_module("kev.serve", run_name="__main__")
