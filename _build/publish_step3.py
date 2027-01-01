#!/usr/bin/env python3
import json, os, subprocess, time, urllib.request, urllib.error
from pathlib import Path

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
# Wait 300s (5 min) from Repo 3, then push Repo 4 (coldchain-vial-tracker)
time.sleep(300)
try:
    out["gh_coldchain_vial_tracker"] = push_github(
        "coldchain-vial-tracker",
        "Laboratory cold-chain temperature excursion checker and vial stability log (-20C and 2-8C).",
        "https://www.usapeptidedepot.com/quality-standards",
    )
except Exception as e:
    out["gh_coldchain_vial_tracker"] = {"ok": False, "err": str(e)[-250:]}

# Wait 300s (5 min), then push Repo 5 (lab-reagent-qa-skill)
time.sleep(300)
try:
    out["gh_lab_reagent_qa_skill"] = push_github(
        "lab-reagent-qa-skill",
        "AI agent skill (SKILL.md) for laboratory reagent QA: CAS check digits, HPLC/MS COA audit, and solubility.",
        "https://www.usapeptidedepot.com/",
    )
except Exception as e:
    out["gh_lab_reagent_qa_skill"] = {"ok": False, "err": str(e)[-250:]}

print(json.dumps(out, indent=2))
