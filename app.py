"""Web app: upload requirement documents, get a contradiction report with citations.

Runs the same pipeline as run_all.sh, one model at a time (they do not fit in 16 GB together):
  split -> candidate pairs -> DeBERTa screen + Qwen fact cards -> Kev screen -> router -> Prolog rules
  -> Judge 1 (our ALICE score, Kev) + text rules -> Judge 2 (Gärtner's original ALICE tree, Qwen)
  -> Thorough only: Qwen's own opinion on the disputed pairs -> report
Kev stays loaded between jobs and is only stopped when Qwen needs the memory. The "Load Kev" button loads
it before a file is uploaded. Each upload becomes its own dataset: data/upload-<time>/docs/ and
runs/upload-<time>/. Only one job runs at a time; others wait in a queue.

Start:  python app.py      then open http://127.0.0.1:8000     (KEV_DIR = where the kev repository is)
"""
import atexit
import os
import queue
import re
import socket
import subprocess
import sys
import threading
import time
import uuid
from datetime import datetime
from pathlib import Path

import httpx
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "pipeline"))
from common import FACTS_CACHE, data_dir, load, out_dir  # noqa: E402
from facts import key as fact_key  # noqa: E402

PY = sys.executable
TAU = 0.8                    # the best threshold in our tests
SIMILARITY = 0.3             # without a names list, 0.3 kept every real contradiction in our tests
KEV_URL = "http://127.0.0.1:8009/docs"
KEV_DIR = Path(os.environ.get("KEV_DIR", ROOT.parent / "kev")).expanduser()
STEPS = ["Reading documents", "Finding pairs to check", "DeBERTa + fact extraction", "Starting Kev",
         "Kev checks unclear pairs", "Prolog + ALICE check", "Original ALICE tree (Qwen)", "Report"]
PV_STEPS = ["Reading documents", "Topic groups + Qwen proposes pairs", "Starting Kev", "Kev gate (decision model)",
            "gpt-oss checks the pairs", "Report"]
PV_STEP_OF = {"split": 0, "propose": 1, "kev_start": 2, "kev_gate": 3, "verify": 4, "report": 5}   # run_all.sh steps
kev_proc = None              # the Kev server this app started; kept running between jobs

app = FastAPI()
jobs: dict[str, dict] = {}
waiting: "queue.Queue[str]" = queue.Queue()


# ---------- API ----------

class UploadedFile(BaseModel):
    name: str
    text: str


class NewJob(BaseModel):
    files: list[UploadedFile]
    mode: str = "pv"          # "pv" (latest: Qwen proposes, Kev gate, gpt-oss verifies), "fast" or "think" (v7)


@app.get("/", response_class=HTMLResponse)
def page():
    return (ROOT / "web" / "index.html").read_text()


@app.get("/api/example")
def example():
    """The hand-written food-delivery documents, to try the app without your own files."""
    docs = sorted((data_dir("small") / "docs").glob("*.md"))
    return [{"name": d.name, "text": d.read_text()} for d in docs]


@app.post("/api/jobs")
def new_job(req: NewJob):
    files = [f for f in req.files if f.text.strip()]
    if not files:
        raise HTTPException(400, "Upload at least one non-empty .md or .txt file.")
    ds = f"upload-{datetime.now():%Y%m%d-%H%M%S}-{uuid.uuid4().hex[:4]}"
    docs = data_dir(ds) / "docs"
    docs.mkdir(parents=True)
    used = set()
    for f in files:
        name = safe_name(f.name, used)
        (docs / name).write_text(f.text)
    mode = req.mode if req.mode in ("pv", "fast", "think") else "pv"
    jobs[ds] = {"id": ds, "state": "waiting", "step": -1, "steps": PV_STEPS if mode == "pv" else STEPS, "detail": "",
                "error": None, "mode": mode, "started": time.time(), "finished": None,
                "files": sorted(used)}
    waiting.put(ds)
    return jobs[ds]


@app.get("/api/jobs/{job_id}")
def job_status(job_id: str):
    job = jobs.get(job_id)
    if not job:
        raise HTTPException(404, "Unknown job")
    out = dict(job, position=queue_position(job_id))
    if job["state"] == "done":
        out["report"] = load(out_dir(job_id) / "report.json")
    return out


@app.get("/api/jobs/{job_id}/report.{fmt}")
def download(job_id: str, fmt: str):
    if job_id not in jobs or fmt not in ("html", "md", "json"):
        raise HTTPException(404)
    path = out_dir(job_id) / f"report.{fmt}"
    if not path.exists():
        raise HTTPException(404, "The report is not ready yet.")
    return FileResponse(path, filename=f"contradiction-report.{fmt}")


def safe_name(name, used):
    """Keep only the file name, plain characters, and .md / .txt. Makes names unique."""
    stem, _, ext = re.sub(r"[^A-Za-z0-9._-]+", "-", name.split("/")[-1].split("\\")[-1]).rpartition(".")
    if ext.lower() not in ("md", "txt"):
        stem, ext = (stem + "." + ext).strip("."), "md"
    stem = stem.strip(".-") or "document"
    name, n = f"{stem}.{ext.lower()}", 2
    while name in used:
        name, n = f"{stem}-{n}.{ext.lower()}", n + 1
    used.add(name)
    return name


def queue_position(job_id):
    return list(waiting.queue).index(job_id) + 1 if job_id in waiting.queue else 0


# ---------- the pipeline, run by one background worker ----------

def run_step(job, args):
    """Run one pipeline script; show its last printed line as progress."""
    proc = subprocess.Popen([PY, f"pipeline/{args[0]}", *args[1:]], cwd=ROOT, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True)
    tail = []
    for line in proc.stdout:
        line = line.strip()
        if line and not line.lower().startswith(("loading", "warning", "fetching")):
            job["detail"] = line
            tail = (tail + [line])[-15:]
    if proc.wait() != 0:
        raise RuntimeError(f"{args[0]} failed:\n" + "\n".join(tail))


def new_sentences(ds):
    """How many sentences of this upload have no cached fact yet."""
    cache = load(FACTS_CACHE) if FACTS_CACHE.exists() else {}
    return sum(fact_key(r["text"]) not in cache for r in load(out_dir(ds) / "requirements.json"))


def kev_running():
    try:
        return httpx.get(KEV_URL, timeout=2).status_code == 200
    except httpx.HTTPError:
        return False


def port_busy(port=8009):
    with socket.socket() as s:
        return s.connect_ex(("127.0.0.1", port)) == 0


# ---------- Kev server: can be loaded ahead of time with the "Load Kev" button ----------
kev = {"state": "off", "since": time.time(), "error": None, "keep_warm": False}
kev_lock = threading.Lock()          # only one thread starts or stops Kev at a time
busy = {"job": False}                # a job is running


def ensure_kev():
    """Make sure the Kev server is up: start it if needed and wait until it answers. Safe to call from the
    warm-up button and from a job at the same time: the second caller simply waits for the first."""
    global kev_proc
    with kev_lock:
        if kev_running():
            if kev["state"] != "ready":
                kev.update(state="ready", since=time.time(), error=None)
            return
        if port_busy():
            kev.update(state="error", error="Port 8009 is used by something that does not answer like Kev. "
                                            "Stop it with: pkill -f kev.serve")
            raise RuntimeError(kev["error"])
        if kev["state"] != "loading":
            kev.update(state="loading", since=time.time(), error=None)
        if not (KEV_DIR / "pyproject.toml").exists():
            kev.update(state="error", error=f"Kev not found in {KEV_DIR}; set KEV_DIR (see README)")
            raise RuntimeError(kev["error"])
        (ROOT / "runs").mkdir(exist_ok=True)
        log = open(ROOT / "runs" / "kev_server.log", "w")
        # low-memory merge (8.8 GB peak instead of 15.9 GB) and saved merged weights: later starts take ~5 s
        kev_proc = subprocess.Popen(["uv", "run", "--extra", "serve", "python", str(ROOT / "tools" / "kev_serve_lowmem.py"),
                                     "--run", "jaredpalmer/kev-4b", "--port", "8009"], cwd=KEV_DIR, stdout=log, stderr=log)
        while not kev_running():
            if kev_proc.poll() is not None or time.time() - kev["since"] > 900:
                kev_proc.terminate()
                kev_proc = None
                kev.update(state="error", error="The Kev server did not start; see runs/kev_server.log")
                raise RuntimeError(kev["error"])
            time.sleep(2)
        kev.update(state="ready", since=time.time())


def warm_kev_in_background():
    def run():
        try:
            ensure_kev()
        except RuntimeError:
            pass                     # the state and the error are shown on the page
    threading.Thread(target=run, daemon=True).start()


@app.get("/api/kev")
def kev_status():
    if kev["state"] in ("off", "ready"):          # notice a Kev started or stopped outside the app
        up = kev_running()
        if up != (kev["state"] == "ready"):
            kev.update(state="ready" if up else "off", since=time.time())
    return {**kev, "seconds": round(time.time() - kev["since"]), "job_running": busy["job"]}


@app.post("/api/kev/start")
def kev_start():
    kev["keep_warm"] = True
    if kev["state"] != "loading" and not kev_running():
        kev.update(state="loading", since=time.time(), error=None)   # show "loading" right away
        warm_kev_in_background()
    return kev_status()


@app.post("/api/kev/stop")
def kev_stop():
    if busy["job"]:
        raise HTTPException(409, "A job is running; Kev is stopped automatically when it is not needed.")
    kev["keep_warm"] = False
    stop_kev()
    return kev_status()


def stop_kev():
    """Stop the Kev server, so Qwen has the memory (Kev-4B and Qwen-9B do not fit in 16 GB together)."""
    global kev_proc
    if kev_proc:
        kev_proc.terminate()
        try:
            kev_proc.wait(timeout=30)
        except subprocess.TimeoutExpired:
            kev_proc.kill()
        kev_proc = None
    subprocess.run(["pkill", "-f", "python -m kev.serve"], check=False)
    subprocess.run(["pkill", "-f", "kev_serve_lowmem"], check=False)
    kev.update(state="off", since=time.time())


atexit.register(stop_kev)


def load_kev_for(job):
    """Wait for Kev (loading it if needed), showing the loading time on the progress page."""
    if kev_running():
        return
    errors = []
    loader = threading.Thread(target=lambda: _try(ensure_kev, errors), daemon=True)
    loader.start()
    while loader.is_alive():
        job["detail"] = f"loading the Kev model ({time.time() - kev['since']:.0f} s)"
        loader.join(1)
    if errors:
        raise RuntimeError(errors[0])


def _try(fn, errors):
    try:
        fn()
    except RuntimeError as e:
        errors.append(str(e))


def process_pv(job):
    """The latest pipeline: ./run_all.sh <ds> pv (it starts and stops Kev and the other models itself)."""
    ds = job["id"]
    stop_kev()                                   # run_all.sh loads every model in turn, one at a time
    timing = out_dir(ds) / "timing.tsv"
    timing.unlink(missing_ok=True)
    proc = subprocess.Popen(["./run_all.sh", ds, "pv"], cwd=ROOT, env={**os.environ, "PY": PY, "KEV_DIR": str(KEV_DIR)},
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    job["step"], tail = 0, []
    for line in proc.stdout:
        line = line.strip()
        if timing.exists():                      # a step is finished when run_all.sh writes its time
            done = [l.split("\t")[0] for l in timing.read_text().splitlines()[1:]]
            if done and done[-1] in PV_STEP_OF:
                job["step"] = min(PV_STEP_OF[done[-1]] + 1, len(PV_STEPS) - 1)
        if line and not line.lower().startswith(("loading", "warning", "fetching")):
            job["detail"] = line
            tail = (tail + [line])[-15:]
    if proc.wait() != 0 or not (out_dir(ds) / "report.json").exists():
        raise RuntimeError("run_all.sh pv failed:\n" + "\n".join(tail))


def process(job):
    ds = job["id"]
    if job["mode"] == "pv":
        return process_pv(job)

    def step(n, detail=""):
        job["step"], job["detail"] = n, detail

    step(0)
    run_step(job, ["split.py", ds])
    if not load(out_dir(ds) / "requirements.json"):
        raise RuntimeError("No sentences found in the uploaded files.")

    step(1)
    run_step(job, ["candidates.py", ds, str(SIMILARITY)])
    pairs = load(out_dir(ds) / "candidates.json")

    step(2, f"{len(pairs)} pairs")
    new = new_sentences(ds)
    if new and kev_running():                # Qwen needs the memory for the extraction
        job["detail"] = f"{new} new sentences to extract: unloading Kev to free memory"
        stop_kev()
    # one model at a time: DeBERTa and Qwen side by side froze a 16 GB Mac on a 148-sentence document
    run_step(job, ["screen_nli.py", ds])
    run_step(job, ["facts.py", ds])
    nli = load(out_dir(ds) / "screen_nli.json")["results"]
    for_kev = sum(r["p_contra"] >= 0.2 for r in nli)

    step(3, "Kev is already loaded" if kev_running() else "loading the Kev model")
    load_kev_for(job)                        # Kev is needed for the ALICE check in any case
    step(4, f"{for_kev} of {len(pairs)} pairs passed DeBERTa")
    run_step(job, ["screen_kev.py", ds])
    run_step(job, ["router.py", ds, str(TAU)])

    step(5)
    run_step(job, ["prolog_check.py", ds])
    run_step(job, ["alice.py", ds])
    run_step(job, ["text_rules.py", ds])

    step(6, "freeing memory for Qwen-9B")
    stop_kev()
    thorough = job["mode"] == "think"
    (out_dir(ds) / "alice_faithful.json").unlink(missing_ok=True)
    if thorough:                             # Gärtner's original tree: only labels findings "confirmed", never
        run_step(job, ["alice_faithful.py", ds])   # changes which are reported, so only in Thorough mode
    if thorough and load(out_dir(ds) / "route.json")["counts"]["llm"]:
        run_step(job, ["judge_llm.py", ds])  # Thorough: Qwen's own opinion on the disputed pairs as well

    step(7)
    run_step(job, ["report.py", ds] + (["thorough"] if thorough else []))


def worker():
    while True:
        ds = waiting.get()
        job = jobs[ds]
        job["state"], job["started"] = "running", time.time()
        busy["job"] = True
        try:
            process(job)
            job["state"] = "done"
        except Exception as e:                   # show the error on the page
            job["state"], job["error"] = "failed", str(e)
        job["finished"] = time.time()
        busy["job"] = False
        if kev["keep_warm"] and waiting.empty() and not kev_running():
            warm_kev_in_background()             # Kev was stopped for Qwen: load it again for the next file


threading.Thread(target=worker, daemon=True).start()

if __name__ == "__main__":
    print("Open http://127.0.0.1:8000")
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="warning")
