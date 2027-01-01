#!/usr/bin/env python3
import json, os, subprocess, time, urllib.request, urllib.error
from pathlib import Path
from huggingface_hub import HfApi

BASE = Path("/workspace/softrank/peptides-bulk/usapeptidedepot.com")
ENV = os.environ.copy()
tok = ENV["GITHUB_TOKEN"]

def run(cmd, cwd=None):
    p = subprocess.run(cmd, cwd=cwd, env=ENV, text=True, capture_output=True, timeout=120)
    return p.returncode, (p.stdout + "\n" + p.stderr).strip()

def push_github(name, desc, homepage):
    rdir = BASE / name
    if not (rdir / ".git").exists():
        run(["git", "init", "-b", "main"], cwd=rdir)
    run(["git", "config", "user.name", "NBK Devs"], cwd=rdir)
    run(["git", "config", "user.email", "nbkdevs@gmail.com"], cwd=rdir)
    run(["git", "add", "."], cwd=rdir)
    run(["git", "commit", "-m", f"Initial release of {name}"], cwd=rdir)
    headers = {"Authorization": f"token {tok}", "Accept": "application/vnd.github+json", "Content-Type": "application/json", "User-Agent": "nbkdevs-cli"}
    payload = json.dumps({"name": name, "description": desc, "homepage": homepage, "private": False}).encode()
    try:
        req = urllib.request.Request("https://api.github.com/user/repos", data=payload, headers=headers, method="POST")
        with urllib.request.urlopen(req) as resp:
            code = resp.status
    except urllib.error.HTTPError as e:
        if e.code == 422:
            req = urllib.request.Request(f"https://api.github.com/repos/nbkdevs/{name}", data=payload, headers=headers, method="PATCH")
            with urllib.request.urlopen(req) as resp:
                code = resp.status
        else:
            raise
    run(["git", "remote", "remove", "origin"], cwd=rdir)
    run(["git", "remote", "add", "origin", f"https://github.com/nbkdevs/{name}.git"], cwd=rdir)
    rc, out = run(["git", "push", "-u", f"https://nbkdevs:{tok}@github.com/nbkdevs/{name}.git", "main", "-q"], cwd=rdir)
    if rc != 0:
        raise RuntimeError(out[-300:])
    return {"ok": True, "http": code, "url": f"https://github.com/nbkdevs/{name}"}

out = {}
# 1. Hugging Face Space immediately
try:
    api = HfApi(token=ENV["HF_TOKEN"])
    repo_id = "iamnazzal/vial-dilution-bench"
    api.create_repo(repo_id=repo_id, repo_type="space", space_sdk="static", exist_ok=True, private=False)
    api.upload_folder(folder_path=str(BASE / "vial-dilution-bench/space"), repo_id=repo_id, repo_type="space", commit_message="Initial release of vial-dilution-bench")
    out["hf"] = {"ok": True, "url": f"https://huggingface.co/spaces/{repo_id}"}
except Exception as e:
    out["hf"] = {"ok": False, "err": str(e)[-250:]}

# 2. Wait 300s (5 min) from Repo 1, then push Repo 2 (vial-dilution-bench)
time.sleep(300)
try:
    out["gh_vial_dilution_bench"] = push_github(
        "vial-dilution-bench",
        "Offline laboratory bench calculator for lyophilized stock concentration and micro-tube aliquots.",
        "https://www.usapeptidedepot.com/",
    )
except Exception as e:
    out["gh_vial_dilution_bench"] = {"ok": False, "err": str(e)[-250:]}

# 3. Wait 300s (5 min), then push Repo 3 (coa-lot-verifier)
time.sleep(300)
try:
    out["gh_coa_lot_verifier"] = push_github(
        "coa-lot-verifier",
        "Analytical COA validator for CAS check digits, HPLC purity grading, and MS ppm error (Rust, Dart, VS Code).",
        "https://www.usapeptidedepot.com/coa-database",
    )
except Exception as e:
    out["gh_coa_lot_verifier"] = {"ok": False, "err": str(e)[-250:]}

print(json.dumps(out, indent=2))
