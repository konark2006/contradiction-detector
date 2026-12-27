"""Shared settings and helpers for all pipeline steps."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FACTS_CACHE = ROOT / "data" / "facts_cache.json"   # Qwen's fact cards, by sentence text (shared by all datasets)
KEV_URL = "http://127.0.0.1:8009/v1/systemone"      # the Kev server (see README)


def model_path(local_name, hub_id):
    """A model in models/<local_name> if it was downloaded there, otherwise the Hugging Face id."""
    local = ROOT / "models" / local_name
    return str(local) if local.exists() else hub_id


MINILM = "sentence-transformers/all-MiniLM-L6-v2"
DEBERTA = model_path("nli-deberta-v3-large", "cross-encoder/nli-deberta-v3-large")
QWEN = model_path("qwen3.5-9b-mlx-4bit", "mlx-community/Qwen3.5-9B-MLX-4bit")


DATA_FOLDERS = ("valid", "others", "uploads")
# data/valid:   published datasets with answer keys (RE'24, S3CDA)
# data/others:  everything else we made (the hand-written "small" example)
# data/uploads: files run from the web app (not part of the project, ignored by git)


def data_dir(name: str) -> Path:
    """Where dataset <name> lives: data/valid/<name> or data/others/<name>.
    The folder holds docs/, gold.json (optional answer key) and names.json (optional component names).
    A new dataset (for example a web-app upload) goes into data/uploads/<name>."""
    for folder in DATA_FOLDERS:
        path = ROOT / "data" / folder / name
        if path.exists():
            return path
    return ROOT / "data" / "uploads" / name


def out_dir(name: str) -> Path:
    d = ROOT / "runs" / name
    d.mkdir(parents=True, exist_ok=True)
    return d


def load(path: Path):
    return json.loads(Path(path).read_text())


def save(path: Path, obj) -> None:
    Path(path).write_text(json.dumps(obj, indent=1))


def pair_key(a: str, b: str) -> tuple:
    """A pair is unordered: (r1, r3) is the same pair as (r3, r1)."""
    return tuple(sorted((a, b)))


def dataset_arg() -> str:
    return sys.argv[1] if len(sys.argv) > 1 else "small"


def texts(run: Path) -> dict:
    """{requirement id: sentence}"""
    return {r["id"]: r["text"] for r in load(run / "requirements.json")}


# The question Kev and Qwen answer about a pair. The examples are deliberately not taken from any test document.
LABELS = ["contradicts", "compatible", "unrelated"]
INSTRUCTIONS = "What is the relationship between requirement A and requirement B?"
CRITERIA = {
    "contradicts": "A and B cannot both be satisfied at the same time: obeying one means breaking the other. This "
                   "includes two requirements about the same situation or component that demand a different value, "
                   "action, timing or behaviour (for example: send the report daily vs weekly; show the button vs "
                   "hide the button)",
    "compatible": "A and B can both be satisfied together, for example when one sets a stricter limit of the same kind "
                  "(a password of at least 12 characters vs at least 8 characters) or adds detail without changing "
                  "what the other demands",
    "unrelated": "A and B are about different things, so they cannot conflict",
}


def limit_mlx_memory(gb=8.0):
    """Cap what Qwen (MLX) may use. Without a cap, batched generation on a large document grew to 12.5 GB and
    froze a 16 GB Mac."""
    import mlx.core as mx
    mx.set_memory_limit(int(gb * 1e9))
    mx.set_cache_limit(int(0.5e9))


def checked_pairs(run):
    """The pairs the judges look at (checked.json, written by alice.py or select_fast.py), as (a, b) tuples."""
    return [tuple(p) for p in load(Path(run) / "checked.json")]
