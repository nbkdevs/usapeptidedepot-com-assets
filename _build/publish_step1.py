#!/usr/bin/env python3
"""Step 1 publisher: GitHub Repo 1 (Tool A + v1.0.0 tag) + Go proxy + all 8 CLI registries."""
import json, os, shutil, subprocess, time, urllib.request, urllib.error
from pathlib import Path

BASE = Path("/workspace/softrank/peptides-bulk/usapeptidedepot.com")
ENV = os.environ.copy()
ENV["PATH"] = "/home/box/.local/bin:/home/box/mm/root/envs/tools/bin:/workspace/tools/flutter/bin:/home/box/.cargo/bin:/usr/local/bin:/usr/bin:/bin:" + ENV.get("PATH", "")

def run(cmd, cwd=None, timeout=180, inp=None):
    p = subprocess.run(cmd, cwd=cwd, env=ENV, input=inp, text=True, capture_output=True, timeout=timeout)
    return p.returncode, (p.stdout + "\n" + p.stderr).strip()

report = {"github": {}, "cli": {}}
tok = ENV["GITHUB_TOKEN"]

def push_github(name, desc, homepage, tag=None):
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
    if tag:
        run(["git", "tag", "-f", tag], cwd=rdir)
        run(["git", "push", f"https://nbkdevs:{tok}@github.com/nbkdevs/{name}.git", f"refs/tags/{tag}", "-q"], cwd=rdir)
    return {"ok": True, "http": code, "url": f"https://github.com/nbkdevs/{name}"}

# 1. GitHub Repo 1 (Tool A)
try:
    report["github"]["lab-molarity-calc"] = push_github(
        "lab-molarity-calc",
        "Analytical chemistry molarity, serial dilution, and amino acid sequence MW calculator (Go, npm, PyPI).",
        "https://www.usapeptidedepot.com/",
        tag="v1.0.0",
    )
except Exception as e:
    report["github"]["lab-molarity-calc"] = {"ok": False, "err": str(e)[-300:]}

# 2. Go Packages indexing (pkg.go.dev)
if report["github"]["lab-molarity-calc"].get("ok"):
    time.sleep(3)
    go_env = ENV.copy()
    go_env["GOPROXY"] = "https://proxy.golang.org"
    p = subprocess.run(["go", "list", "-m", "github.com/nbkdevs/lab-molarity-calc@v1.0.0"], env=go_env, text=True, capture_output=True, timeout=60)
    report["cli"]["go"] = {"ok": p.returncode == 0, "url": "https://pkg.go.dev/github.com/nbkdevs/lab-molarity-calc", "out": (p.stdout + p.stderr).strip()[-250:]}

# 3. npm (Tool A)
rc, out = run(["npm", "publish", "--access", "public", f"--//registry.npmjs.org/:_authToken={ENV['NPM_TOKEN']}"], cwd=BASE / "lab-molarity-calc/packages/npm")
report["cli"]["npm"] = {"ok": rc == 0, "url": "https://www.npmjs.com/package/lab-molarity-calc", "out": out[-250:]}

# 4. PyPI (Tool A)
pydir = BASE / "lab-molarity-calc/packages/pypi"
if (pydir / "dist").exists(): shutil.rmtree(pydir / "dist")
rc_b, out_b = run(["python3", "-m", "build"], cwd=pydir)
if rc_b == 0:
    dist_files = [str(p) for p in (pydir / "dist").glob("*")]
    rc, out = run(["twine", "upload", "-u", "__token__", "-p", ENV["PYPI_TOKEN"], "--non-interactive", *dist_files], cwd=pydir)
else:
    rc, out = rc_b, out_b
report["cli"]["pypi"] = {"ok": rc == 0, "url": "https://pypi.org/project/lab-molarity-calc/", "out": out[-250:]}

# 5. crates.io (Tool C)
rc, out = run(["cargo", "publish", "--token", ENV["CARGO_REGISTRY_TOKEN"], "--allow-dirty"], cwd=BASE / "coa-lot-verifier/packages/crates")
report["cli"]["crates"] = {"ok": rc == 0, "url": "https://crates.io/crates/coa_lot_verifier", "out": out[-250:]}

# 6. pub.dev (Tool C)
rc, out = run(["dart", "pub", "publish", "--force"], cwd=BASE / "coa-lot-verifier/packages/pub")
report["cli"]["pub"] = {"ok": rc == 0, "url": "https://pub.dev/packages/coa_lot_verifier", "out": out[-250:]}

# 7. RubyGems (Tool D)
gdir = BASE / "coldchain-vial-tracker/packages/rubygems"
for old in gdir.glob("*.gem"): old.unlink()
rc_b, out_b = run(["gem", "build", "coldchain_vial_tracker.gemspec"], cwd=gdir)
if rc_b == 0:
    gem_file = str(next(gdir.glob("*.gem")))
    rc, out = run(["gem", "push", gem_file], cwd=gdir, timeout=60, inp="\n")
    Path(gem_file).unlink(missing_ok=True)
else:
    rc, out = rc_b, out_b
report["cli"]["rubygems"] = {"ok": rc == 0, "url": "https://rubygems.org/gems/coldchain_vial_tracker", "out": out[-250:]}

# 8. Docker Hub (Tool D via ocipush + README PATCH)
ddir = BASE / "coldchain-vial-tracker/packages/docker"
ENV["DOCKERHUB_USER"] = "iamnazzal"
rc, out = run([
    "/workspace/softrank/tools/ocipush/ocipush",
    "-base", "node:22-alpine",
    "-dir", str(ddir),
    "-dest", "iamnazzal/coldchain-vial-tracker",
    "-tags", "1.0.0,latest",
    "-cmd", "node /app/server.js",
    "-port", "8080",
    "-env", "NODE_ENV=production;PORT=8080",
    "-labels", "org.opencontainers.image.title=coldchain-vial-tracker;org.opencontainers.image.source=https://github.com/nbkdevs/coldchain-vial-tracker;org.opencontainers.image.url=https://www.usapeptidedepot.com/quality-standards;org.opencontainers.image.licenses=MIT",
], cwd=BASE, timeout=180)
readme_http = None
if rc == 0:
    try:
        readme_txt = (ddir / "README.md").read_text(encoding="utf-8")
        lreq = urllib.request.Request("https://hub.docker.com/v2/users/login/", data=json.dumps({"username": "iamnazzal", "password": ENV["DOCKERHUB_TOKEN"]}).encode(), headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(lreq) as resp:
            jwt = json.loads(resp.read().decode())["token"]
        preq = urllib.request.Request("https://hub.docker.com/v2/repositories/iamnazzal/coldchain-vial-tracker/", data=json.dumps({"description": "Laboratory cold-chain temperature excursion checker for -20C and 2-8C vial storage.", "full_description": readme_txt}).encode(), headers={"Content-Type": "application/json", "Authorization": f"JWT {jwt}"}, method="PATCH")
        with urllib.request.urlopen(preq) as resp:
            readme_http = resp.status
    except Exception as e:
        readme_http = f"ERR:{e}"
report["cli"]["docker"] = {"ok": rc == 0, "url": "https://hub.docker.com/r/iamnazzal/coldchain-vial-tracker", "readme_http": readme_http, "out": out[-250:]}

# 9. Hugging Face Space (Tool B)
try:
    from huggingface_hub import HfApi
    api = HfApi(token=ENV["HF_TOKEN"])
    repo_id = "iamnazzal/vial-dilution-bench"
    api.create_repo(repo_id=repo_id, repo_type="space", space_sdk="static", exist_ok=True, private=False)
    api.upload_folder(folder_path=str(BASE / "vial-dilution-bench/space"), repo_id=repo_id, repo_type="space", commit_message="Initial release of vial-dilution-bench")
    report["cli"]["hf"] = {"ok": True, "url": f"https://huggingface.co/spaces/{repo_id}"}
except Exception as e:
    report["cli"]["hf"] = {"ok": False, "url": "https://huggingface.co/spaces/iamnazzal/vial-dilution-bench", "out": str(e)[-250:]}

# 10. ClawHub (Tool E)
rc, out = run([
    "/home/box/.local/bin/clawhub", "publish", str(BASE / "lab-reagent-qa-skill"),
    "--slug", "lab-reagent-qa-skill", "--name", "Lab Reagent QA & Solubility Reference Skill",
    "--owner", "nbkdevs", "--version", "1.0.0", "--changelog", "Initial release", "--tags", "latest"
], cwd=BASE)
report["cli"]["clawhub"] = {"ok": rc == 0, "url": "https://clawhub.ai/nbkdevs/skills/lab-reagent-qa-skill", "out": out[-250:]}

(BASE / "_build/publish-step1.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
print(json.dumps(report, indent=2))
