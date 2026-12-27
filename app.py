"""Web app: pick a dataset or upload your own requirement documents, get a contradiction report.

It runs the pipeline (./run_all.sh <dataset>), one model at a time (they do not fit in 16 GB together):
  split -> Qwen proposes pairs -> Kev gate (decision model) -> gpt-oss checks the pairs -> report
Jobs wait in a queue and run one after another. The page shows every job with a live progress bar.
The "Load Kev" button prepares Kev before you start (the first start ever builds its merged weights, ~2 min).

Start:  python app.py      then open http://127.0.0.1:8000
        KEV_DIR = where the kev repository is (default ../test_ckl/kev or ../kev)
"""
import atexit
import json
import os
import queue
import re
import shutil
import signal
import socket
import subprocess
import sys
import threading
import time
from datetime import datetime
from pathlib import Path

import importlib.util

import httpx
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "pipeline"))
from common import data_dir, load, out_dir, pair_key  # noqa: E402

PY = sys.executable
KEV_URL = "http://127.0.0.1:8009/docs"
KEV_DIR = Path(os.environ.get("KEV_DIR") or (ROOT.parent / "test_ckl" / "kev" if (ROOT.parent / "test_ckl" / "kev").exists()
                                             else ROOT.parent / "kev")).expanduser()

# The steps of ./run_all.sh <ds>, as shown on the page. "key" is the name run_all.sh writes in timing.tsv.
STEPS = [
    {"key": "split", "label": "Reading documents"},
    {"key": "propose", "label": "Qwen proposes pairs"},
    {"key": "kev_start", "label": "Starting Kev"},
    {"key": "kev_gate", "label": "Kev gate"},
    {"key": "verify", "label": "gpt-oss checks pairs"},
    {"key": "report", "label": "Report"},
]
SECONDS_PER_ANSWER = 4.5      # one gpt-oss answer (measured on the saved runs)

app = FastAPI()
jobs = {}                     # job id -> job (a dict, sent to the page as JSON)
processes = {}                # job id -> the running ./run_all.sh process
waiting = queue.Queue()       # ids of the jobs that wait for their turn


# =================================================================================================================
# Datasets: data/valid (published, with answer keys) and data/others (ours)
# =================================================================================================================

def list_dataset_folder(folder):
    """Every dataset in data/<folder>/, with a short description for the page."""
    claude = load(ROOT / "results" / "claude_baseline" / "f1.json")
    kev_file = ROOT / "results" / "kev_gate" / "f1.json"         # tools/kev_gate_f1.py
    kev_gate = load(kev_file)["f1"] if kev_file.exists() else {}
    found = []
    for path in sorted((ROOT / "data" / folder).iterdir()):
        docs_dir = path / "docs"
        if not docs_dir.is_dir():
            continue
        docs = sorted(d.name for d in docs_dir.iterdir() if d.suffix in (".md", ".txt"))
        gold = load(path / "gold.json") if (path / "gold.json").exists() else None
        lines = sum(len([l for l in (docs_dir / d).read_text().splitlines() if l.strip()]) for d in docs)
        found.append({"name": path.name,
                      "folder": folder,
                      "documents": docs,
                      "lines": lines,
                      "source": (gold or {}).get("source", "hand-written example" if folder == "others" else ""),
                      "answer_key": len(gold["contradictions"]) if gold else None,
                      "saved_result": score(path.name, path.name) if (out_dir(path.name) / "report.json").exists() else None,
                      "kev_gate": kev_gate.get(path.name),
                      "claude_f1": claude["f1"].get(path.name)})
    return found


@app.get("/api/datasets")
def datasets():
    return {"valid": list_dataset_folder("valid"), "others": list_dataset_folder("others")}


@app.get("/api/datasets/{name}/text")
def dataset_text(name: str):
    """The documents of one dataset, for the preview."""
    docs_dir = data_dir(name) / "docs"
    if not docs_dir.is_dir():
        raise HTTPException(404, "Unknown dataset")
    return [{"name": d.name, "text": d.read_text()} for d in sorted(docs_dir.iterdir()) if d.suffix in (".md", ".txt")]


@app.get("/api/datasets/{name}/report")
def saved_report(name: str):
    """The report of the last full run saved in runs/<name>/ (no model is started)."""
    path = out_dir(name) / "report.json"
    if not path.exists():
        raise HTTPException(404, "No saved run for this dataset")
    return {"report": load(path), "score": score(name, name)}


def score(ds, run_name):
    """Precision, recall and F1 of runs/<run_name>/report.json against data/<ds>/gold.json (None without a key)."""
    gold_file = data_dir(ds) / "gold.json"
    report_file = out_dir(run_name) / "report.json"
    if not gold_file.exists() or not report_file.exists():
        return None
    gold = {pair_key(g["a"], g["b"]) for g in load(gold_file)["contradictions"]}
    found = {pair_key(c["a"]["id"], c["b"]["id"]) for c in load(report_file)["contradictions"]}
    correct = found & gold
    precision = len(correct) / len(found) if found else 0.0
    recall = len(correct) / len(gold) if gold else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {"precision": round(precision, 2), "recall": round(recall, 2), "f1": round(f1, 2),
            "correct": len(correct), "in_key": len(gold), "false_alarms": len(found - gold)}


# =================================================================================================================
# Jobs: one job = one run of the pipeline on one dataset
# =================================================================================================================

class UploadedFile(BaseModel):
    name: str
    text: str


class NewJob(BaseModel):
    dataset: str = ""                 # a dataset from data/valid or data/others ...
    files: list[UploadedFile] = []    # ... or your own files
    reuse_answers: bool = True        # reuse gpt-oss answers saved for the same questions (same result, faster)


@app.get("/", response_class=HTMLResponse)
def page():
    return (ROOT / "web" / "index.html").read_text()


def missing_setup():
    """What a run still needs (the app itself can be open while ./setup.sh downloads these)."""
    missing = []
    if not all(importlib.util.find_spec(m) for m in ("torch", "mlx_lm", "transformers")):
        missing.append("the model libraries")
    oss = ROOT / "models" / "gpt-oss-20b-mxfp4-q4"
    if not (oss / "config.json").exists() or list(oss.glob(".cache/huggingface/download/**/*.incomplete")):
        missing.append("gpt-oss-20b (about 10 GB)")
    if not (KEV_DIR / ".venv").exists():
        missing.append("Kev")
    return missing


@app.get("/api/setup")
def setup_status():
    missing = missing_setup()
    return {"ready": not missing, "missing": missing}


@app.post("/api/jobs")
def new_job(request: NewJob):
    if missing := missing_setup():
        raise HTTPException(503, "Still setting up: waiting for " + ", ".join(missing) +
                                 ". Saved results can be opened meanwhile; Run works once ./setup.sh has finished.")
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    if request.dataset:
        source = data_dir(request.dataset)
        if not (source / "docs").is_dir() or "uploads" in source.parts:
            raise HTTPException(400, "Unknown dataset")
        job_id = f"{request.dataset}-{stamp}"
        shutil.copytree(source, data_dir(job_id))                    # docs (+ gold.json, so the job gets a score)
        cache = out_dir(request.dataset) / "verify_cache.json"
        if request.reuse_answers and cache.exists():
            out_dir(job_id).mkdir(parents=True, exist_ok=True)
            shutil.copy(cache, out_dir(job_id) / "verify_cache.json")
        title, names = request.dataset, [d.name for d in sorted((source / "docs").iterdir())]
    else:
        files = [f for f in request.files if f.text.strip()]
        if not files:
            raise HTTPException(400, "Choose a dataset or upload at least one non-empty .md or .txt file.")
        job_id = f"upload-{stamp}"
        docs = data_dir(job_id) / "docs"
        docs.mkdir(parents=True)
        names = []
        for f in files:
            name = safe_file_name(f.name, names)
            (docs / name).write_text(f.text)
            names.append(name)
        title = names[0] if len(names) == 1 else f"{len(names)} uploaded files"
    lines = sum(len([l for l in p.read_text().splitlines() if l.strip()]) for p in (data_dir(job_id) / "docs").iterdir())
    jobs[job_id] = {"id": job_id, "title": title, "files": names, "lines": lines, "dataset": request.dataset,
                    "state": "waiting", "step": -1, "steps": [s["label"] for s in STEPS], "detail": "",
                    "error": None, "created": time.time(), "started": None, "finished": None,
                    "step_started": None, "requirements": None, "candidates": None,
                    "questions": None, "answered": 0, "progress": 0, "eta": None, "rounds": []}
    waiting.put(job_id)
    return job_view(jobs[job_id])


@app.get("/api/jobs")
def all_jobs():
    """Every job, newest first (for the job queue)."""
    return [job_view(j) for j in sorted(jobs.values(), key=lambda j: -j["created"])]


@app.get("/api/jobs/{job_id}")
def one_job(job_id: str):
    job = find_job(job_id)
    view = job_view(job)
    if job["state"] == "done":
        view["report"] = load(out_dir(job_id) / "report.json")
        view["score"] = score(job_id, job_id)
    return view


@app.delete("/api/jobs/{job_id}")
def cancel_job(job_id: str):
    """Cancel a waiting job, or stop a running one."""
    job = find_job(job_id)
    if job["state"] == "waiting":
        job["state"], job["finished"] = "cancelled", time.time()
    elif job["state"] == "running" and job_id in processes:
        os.killpg(processes[job_id].pid, signal.SIGTERM)         # run_all.sh and every model it started
        job["state"] = "cancelled"
    return job_view(job)


@app.get("/api/jobs/{job_id}/report.{fmt}")
def download(job_id: str, fmt: str):
    find_job(job_id)
    path = out_dir(job_id) / f"report.{fmt}"
    if fmt not in ("html", "md", "json") or not path.exists():
        raise HTTPException(404, "The report is not ready yet.")
    return FileResponse(path, filename=f"contradiction-report-{job_id}.{fmt}")


def find_job(job_id):
    if job_id not in jobs:
        raise HTTPException(404, "Unknown job")
    return jobs[job_id]


def job_view(job):
    """The job as the page sees it, with its place in the queue."""
    waiting_ids = [j for j in list(waiting.queue) if jobs[j]["state"] == "waiting"]
    position = waiting_ids.index(job["id"]) + 1 if job["id"] in waiting_ids else 0
    return {**job, "position": position}


def safe_file_name(name, used):
    """Keep only the file name, plain characters, and .md / .txt. Makes names unique."""
    name = name.replace("\\", "/").split("/")[-1]
    name = re.sub(r"[^A-Za-z0-9._-]+", "-", name)
    stem, _, ext = name.rpartition(".")
    if ext.lower() not in ("md", "txt"):
        stem, ext = name, "md"
    stem = stem.strip(".-") or "document"
    ext = ext.lower()
    candidate, n = f"{stem}.{ext}", 2
    while candidate in used:
        candidate, n = f"{stem}-{n}.{ext}", n + 1
    return candidate


# =================================================================================================================
# Live progress: which step is running, and an estimate of the time left
# =================================================================================================================

ROUND_2_SHARE = 0.75


def estimated_seconds(job):
    """How long each step will take, from the measured speed of the saved runs."""
    n = job["requirements"] or max(job["lines"], 5)       # before splitting: one requirement per line
    pairs = job["candidates"] or round(1.2 * n)          # before proposing: about 1.2 pairs per requirement
    if job["questions"] is not None:                     # gpt-oss said how many new questions it will ask
        verify = 12 + SECONDS_PER_ANSWER * job["questions"]
    else:
        verify = 15 + 3.5 * pairs
    return {"split": 2, "propose": 20 + 1.5 * n, "kev_start": 7, "kev_gate": 0.5 * pairs, "verify": verify,
            "report": 1}


def update_progress(job):
    estimate = estimated_seconds(job)
    total = sum(estimate.values())
    done = sum(estimate[s["key"]] for s in STEPS[:max(job["step"], 0)])
    key = STEPS[max(job["step"], 0)]["key"]
    in_step = time.time() - (job["step_started"] or time.time())
    if key == "verify" and job["questions"]:
        fraction = job["answered"] / job["questions"]
    else:
        fraction = in_step / estimate[key]
    current = estimate[key] * min(fraction, 0.95)       # never show 100% before the step is really finished
    job["progress"] = max(job["progress"], round(100 * (done + current) / total, 1))   # the bar never goes back
    job["eta"] = round(max(total - done - current, 1))


def read_line(job, line):
    """Pick numbers for the progress estimate out of the pipeline's printed lines."""
    if m := re.search(r"pv: (\d+) requirements in", line):
        job["requirements"] = int(m.group(1))
    elif m := re.search(r"-> (\d+) to verify", line):
        job["candidates"] = int(m.group(1))
    elif m := re.search(r"reverify: (\d+) new questions to ask", line):
        # gpt-oss asks in two rounds: A->B for every pair, then B->A only where needed.
        # Round 2 is about 75% of round 1 on the saved runs (44-94%), so count it in from the start.
        job["rounds"].append(int(m.group(1)))
        expected_round_2 = round(ROUND_2_SHARE * job["rounds"][0]) if len(job["rounds"]) == 1 else 0
        job["questions"] = sum(job["rounds"]) + expected_round_2
    elif m := re.search(r"reverify: (\d+) asked", line):
        job["answered"] = int(m.group(1))


def finished_steps(job):
    """The steps run_all.sh has finished (it writes one line per step into timing.tsv)."""
    timing = out_dir(job["id"]) / "timing.tsv"
    if not timing.exists():
        return []
    return [line.split("\t")[0] for line in timing.read_text().splitlines()[1:]]


def run_pipeline(job):
    """./run_all.sh <id>, reading its output to show the progress."""
    stop_kev()                                    # run_all.sh loads every model in turn: nothing else may be loaded
    (out_dir(job["id"]) / "timing.tsv").unlink(missing_ok=True)
    env = {**os.environ, "PY": PY, "KEV_DIR": str(KEV_DIR), "NO_SCORE": "1"}
    process = subprocess.Popen(["./run_all.sh", job["id"]], cwd=ROOT, env=env, text=True,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT, start_new_session=True)
    processes[job["id"]] = process
    job["step"], job["step_started"] = 0, time.time()
    last_lines = []
    for line in process.stdout:
        line = line.strip()
        done = finished_steps(job)
        step = len([s for s in done if s in [x["key"] for x in STEPS]])
        if step != job["step"] and step < len(STEPS):
            job["step"], job["step_started"] = step, time.time()
        if line and not line.lower().startswith(("loading", "warning", "fetching")):
            read_line(job, line)
            job["detail"] = line[:300]
            last_lines = (last_lines + [line])[-15:]
    process.wait()
    processes.pop(job["id"], None)
    if job["state"] == "cancelled":
        return
    if process.returncode != 0 or not (out_dir(job["id"]) / "report.json").exists():
        raise RuntimeError("The pipeline stopped with an error:\n" + "\n".join(last_lines))


def progress_ticker():
    """Update the time estimate of the running job every second (also while no line is printed)."""
    while True:
        for job in list(jobs.values()):
            if job["state"] == "running":
                update_progress(job)
        time.sleep(1)


def worker():
    """Runs the jobs one after another."""
    while True:
        job = jobs[waiting.get()]
        if job["state"] != "waiting":                # cancelled while waiting
            continue
        job["state"], job["started"] = "running", time.time()
        try:
            run_pipeline(job)
            if job["state"] == "running":
                job["state"], job["step"], job["progress"], job["eta"] = "done", len(STEPS), 100, 0
        except Exception as error:                   # shown on the page
            job["state"], job["error"] = "failed", str(error)
        job["finished"] = time.time()
        if waiting.empty():
            kev["keep_warm"] = False                 # the run stopped Kev after its gate; it stays off to free the memory


# =================================================================================================================
# Kev: the "Load Kev" button starts it ahead of time
# =================================================================================================================
kev = {"state": "off", "since": time.time(), "error": None, "keep_warm": False}
kev_lock = threading.Lock()
kev_process = None


def kev_answers():
    try:
        return httpx.get(KEV_URL, timeout=2).status_code == 200
    except httpx.HTTPError:
        return False


def port_8009_busy():
    with socket.socket() as s:
        return s.connect_ex(("127.0.0.1", 8009)) == 0


def any_job_running():
    return any(j["state"] == "running" for j in jobs.values())


def start_kev():
    """Start the Kev server and wait until it answers (from the saved merged weights: ~5 s)."""
    global kev_process
    with kev_lock:
        if kev_answers():
            kev.update(state="ready", since=time.time(), error=None)
            return
        if port_8009_busy():
            kev.update(state="error", error="Port 8009 is used by another program. Stop it with: pkill -f kev.serve")
            return
        if not (KEV_DIR / "pyproject.toml").exists():
            kev.update(state="error", error=f"Kev not found in {KEV_DIR}; set KEV_DIR (see README)")
            return
        kev.update(state="loading", since=time.time(), error=None)
        (ROOT / "runs").mkdir(exist_ok=True)
        log = open(ROOT / "runs" / "kev_server.log", "w")
        command = ["uv", "run", "--extra", "serve", "python", str(ROOT / "tools" / "kev_serve_lowmem.py"),
                   "--run", "jaredpalmer/kev-4b", "--port", "8009"]
        kev_process = subprocess.Popen(command, cwd=KEV_DIR, stdout=log, stderr=log)
        while not kev_answers():
            if kev_process.poll() is not None or time.time() - kev["since"] > 900:
                kev_process.terminate()
                kev_process = None
                kev.update(state="error", error="Kev did not start; see runs/kev_server.log")
                return
            time.sleep(1)
        kev.update(state="ready", since=time.time())


def start_kev_in_background():
    if any_job_running():
        return                                    # a run uses the memory; Kev is started again after it
    threading.Thread(target=start_kev, daemon=True).start()


def stop_kev():
    """Stop Kev, so the next model has the memory."""
    global kev_process
    if kev_process:
        kev_process.terminate()
        try:
            kev_process.wait(timeout=30)
        except subprocess.TimeoutExpired:
            kev_process.kill()
        kev_process = None
    subprocess.run(["pkill", "-f", "kev_serve_lowmem"], check=False)
    subprocess.run(["pkill", "-f", "python -m kev.serve"], check=False)
    kev.update(state="off", since=time.time())


@app.get("/api/kev")
def kev_status():
    if any_job_running():                         # during a run, run_all.sh starts and stops Kev itself
        step = next((j["step"] for j in jobs.values() if j["state"] == "running"), -1)
        state = "in use" if step in (2, 3) else "paused"
        return {**kev, "state": state, "seconds": 0, "job_running": True}
    if kev["state"] in ("off", "ready"):          # notice a Kev started or stopped outside the app
        up = kev_answers()
        if up != (kev["state"] == "ready"):
            kev.update(state="ready" if up else "off", since=time.time())
    first_time = not (Path.home() / ".cache" / "kev-merged" / "kev-4b-merged.safetensors").exists()
    return {**kev, "seconds": round(time.time() - kev["since"]), "job_running": False, "first_time": first_time}


@app.post("/api/kev/start")
def kev_start():
    kev["keep_warm"] = True
    if kev["state"] != "loading":
        kev.update(state="loading", since=time.time(), error=None)
        start_kev_in_background()
    return kev_status()


@app.post("/api/kev/stop")
def kev_stop():
    kev["keep_warm"] = False
    if not any_job_running():
        stop_kev()
    return kev_status()


atexit.register(stop_kev)
threading.Thread(target=worker, daemon=True).start()
threading.Thread(target=progress_ticker, daemon=True).start()

if __name__ == "__main__":
    print("Open http://127.0.0.1:8000")
    uvicorn.run(app, host="127.0.0.1", port=int(os.environ.get("PORT", 8000)), log_level="warning")
