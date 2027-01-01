#!/usr/bin/env python3
import json, os, re, subprocess, time, urllib.request, urllib.error, zipfile, math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path("/workspace/softrank/peptides-bulk/usapeptidedepot.com")
KIT = BASE / "browser-kits"
SCR = BASE / "screenshots"
HOME = "https://www.usapeptidedepot.com/"
DISC = "For laboratory research use only. Not medical advice."

def font(n, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, n)

def background(w, h):
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(1, h-1)
        d.line([(0,y),(w,y)], fill=(int(232-24*t), int(242-18*t), int(240-10*t)))
    nodes = [(0.72,0.30),(0.80,0.22),(0.88,0.30),(0.88,0.43),(0.80,0.51),(0.72,0.43),
             (0.96,0.22),(0.96,0.51),(0.80,0.65),(0.88,0.73),(0.64,0.51),(0.64,0.68)]
    edges = [(0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(2,6),(3,7),(4,8),(8,9),(5,10),(10,11)]
    pts = [(int(x*w), int(y*h)) for x,y in nodes]
    for a,b in edges:
        d.line([pts[a],pts[b]], fill=(157,190,186), width=max(2,w//400))
    r = max(4,w//110)
    for i,(x,y) in enumerate(pts):
        d.ellipse([x-r,y-r,x+r,y+r], fill=(36,112,112) if i%3==0 else (118,163,160))
    return img

theme = BASE / "_build" / "chrome-theme"
(theme / "images").mkdir(parents=True, exist_ok=True)
background(1600,1000).save(theme/"images"/"ntp.png")
icon = Image.new("RGBA",(128,128),(0,0,0,0))
d = ImageDraw.Draw(icon)
d.rounded_rectangle([16,16,112,112], radius=22, fill=(24,91,94,255))
pts=[(64+29*math.cos(math.radians(a)),64+29*math.sin(math.radians(a))) for a in range(-90,270,60)]
d.line(pts+[pts[0]], fill=(235,247,244,255), width=4)
for x,y in pts:
    d.ellipse([x-6,y-6,x+6,y+6], fill=(235,247,244,255))
icon.save(theme/"images"/"icon128.png")

manifest = {
 "manifest_version":3, "name":"Sage Lab Bench", "version":"1.0.0",
 "description":"A calm sage and deep-teal browser theme inspired by clean analytical laboratories, with a subtle molecular pattern.",
 "homepage_url":HOME, "icons":{"128":"images/icon128.png"},
 "theme":{
   "images":{"theme_ntp_background":"images/ntp.png"},
   "colors":{
     "frame":[24,91,94], "frame_inactive":[77,122,122], "toolbar":[240,247,245],
     "toolbar_text":[29,55,55], "tab_text":[29,55,55], "tab_background_text":[255,255,255],
     "background_tab":[45,105,107], "bookmark_text":[29,55,55],
     "ntp_background":[225,237,235], "ntp_text":[29,55,55], "ntp_link":[20,105,111],
     "button_background":[240,247,245]},
   "properties":{"ntp_background_alignment":"center","ntp_background_repeat":"no-repeat"}
 }
}
(theme/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
with zipfile.ZipFile(KIT/"sage-lab-bench-chrome-theme-1.0.0.zip","w",zipfile.ZIP_DEFLATED) as z:
    for p in sorted(theme.rglob("*")):
        if p.is_file(): z.write(p,p.relative_to(theme))

shot = background(1280,800)
d=ImageDraw.Draw(shot)
d.rectangle([0,0,1280,44],fill=(24,91,94))
d.rounded_rectangle([140,8,370,60],radius=10,fill=(240,247,245))
d.rectangle([0,44,1280,108],fill=(240,247,245))
d.text((175,18),"New Tab",font=font(16),fill=(29,55,55))
d.rounded_rectangle([90,58,1190,96],radius=19,fill=(255,255,255))
shot.save(SCR/"chrome-theme-screenshot-1280x800.png")
tile=background(440,280)
d=ImageDraw.Draw(tile)
d.text((28,100),"Sage Lab",font=font(38,True),fill=(24,91,94))
d.text((28,146),"Bench",font=font(38,True),fill=(24,91,94))
tile.save(SCR/"chrome-theme-tile-440x280.png")

repo=BASE/"lab-reagent-qa-skill"
docs=repo/"docs"
docs.mkdir(exist_ok=True)
page = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lab Reagent QA Reference</title>
<meta name="description" content="Laboratory reference for checking CAS registry numbers, HPLC and mass spectrometry results, amino acid sequence properties, and storage records.">
<link rel="canonical" href="https://nbkdevs.github.io/lab-reagent-qa-skill/">
<style>
body{margin:0;background:#f6f8f7;color:#203333;font:17px/1.6 system-ui,-apple-system,sans-serif}
header{background:#185b5e;color:white;padding:42px 20px}
header div,main,footer{max-width:960px;margin:auto}
main,footer{padding:20px}
h1{margin:0 0 10px;font-size:2.1rem} h2{font-size:1.3rem;margin-top:0}
section{background:white;border:1px solid #dce5e2;border-radius:12px;padding:24px;margin:18px 0}
label{display:flex;flex-direction:column;gap:4px;font-size:.93rem}
input{padding:9px;border:1px solid #b6c8c5;border-radius:6px;font:inherit}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px}
button{margin-top:14px;padding:10px 18px;border:0;border-radius:6px;background:#185b5e;color:white;font:inherit;cursor:pointer}
pre{white-space:pre-wrap;background:#f1f5f4;padding:14px;border-radius:8px;font-size:.92rem}
a{color:#11676b} code{background:#edf2f0;padding:2px 5px;border-radius:4px}
footer{padding:10px 20px 36px;color:#506363;font-size:.9rem}
</style>
</head>
<body>
<header><div>
<h1>Lab Reagent QA Reference</h1>
<p>A practical guide for reviewing incoming laboratory reagent lots and their certificates of analysis (COAs).</p>
</div></header>
<main>
<p><strong>DISCLAIMER</strong></p>
<section>
<h2>1. Match the lot and check its CAS number</h2>
<p>Compare the lot identifier on the container with the identifier on its certificate. A CAS Registry Number has three groups of digits separated by hyphens. Join the first two groups, multiply digits from right to left by 1, 2, 3 and so on, and add the products. The last digit of that sum must equal the check digit.</p>
<p>Example: for water, 7732-18-5, the sum is 1×8 + 2×1 + 3×2 + 4×3 + 5×7 + 6×7 = 105, and 105 ends in 5.</p>
<div class="grid"><label>CAS Registry Number<input id="cas" value="7732-18-5"></label></div>
<button id="casBtn">Check CAS number</button>
<pre id="casOut" aria-live="polite"></pre>
</section>
<section>
<h2>2. Review HPLC purity and mass spectrometry</h2>
<p>HPLC area percentage describes the chromatographic profile. Record the threshold specified by your laboratory or supplier. Mass error compares the observed mass with the theoretical mass: <code>ppm = (observed − theoretical) / theoretical × 1,000,000</code>. Compare values on the same basis (monoisotopic or average) and check any adducts or charge states. Use the tolerance of the instrument and method.</p>
<div class="grid">
<label>Reported HPLC purity (%)<input id="hplc" type="number" step="any" value="99.2"></label>
<label>Minimum HPLC purity (%)<input id="minimum" type="number" step="any" value="98"></label>
<label>Theoretical mass (Da)<input id="theo" type="number" step="any" value="1000"></label>
<label>Observed mass (Da)<input id="obs" type="number" step="any" value="1000.02"></label>
<label>Mass tolerance (ppm)<input id="tol" type="number" step="any" value="50"></label>
</div>
<button id="msBtn">Review analytical results</button>
<pre id="msOut" aria-live="polite"></pre>
</section>
<section>
<h2>3. Estimate sequence charge and hydropathy</h2>
<p>For an amino acid sequence, count basic residues (K, R) and acidic residues (D, E), with H contributing about +0.1 and the termini approximately cancelling near neutral pH. Average the Kyte–Doolittle hydropathy values for a rough indication of hydrophobicity. These estimates do not replace a supplier's solubility data; test a small amount first. Modified termini and disulfide bonds can change the result.</p>
</section>
<section>
<h2>4. Review storage records</h2>
<p>Use the storage range printed on the container or COA. Mark each reading outside that range, record how long the condition lasted, and calculate the cumulative excursion time. Keep the affected lot separate until your laboratory reviews the record. Follow the supplier's instructions rather than inferring remaining shelf life from temperature alone.</p>
</section>
<section>
<h2>Reference and workflow file</h2>
<p>You can browse lot-specific analysis reports from suppliers of <a href="https://www.usapeptidedepot.com/">research peptides USA</a> to see how these fields are reported. The complete agent workflow is available as <a href="SKILL.md">SKILL.md</a> and in the <a href="https://github.com/nbkdevs/lab-reagent-qa-skill">source repository</a>.</p>
</section>
</main>
<footer>DISCLAIMER</footer>
<script src="qa.js"><\/script>
</body>
</html>
""".replace("DISCLAIMER",DISC)
(docs/"index.html").write_text(page)
js = r"""function casCheck(raw) {
 const s=raw.trim();
 if(!/^\d{2,7}-\d{2}-\d$/.test(s)) return false;
 const digits=s.replaceAll('-','');
 let sum=0;
 for(let i=0;i<digits.length-1;i++) sum += Number(digits[digits.length-2-i])*(i+1);
 return sum%10===Number(digits[digits.length-1]);
}
function review(h,min,t,o,tol) {
 if([h,min,t,o,tol].some(v=>!Number.isFinite(v)) || h<0||h>100||min<0||min>100||t<=0||o<=0||tol<0)
   throw new Error('Enter purity values from 0 to 100, positive masses, and a non-negative tolerance.');
 const delta=o-t, ppm=delta/t*1e6;
 return 'HPLC: ' + h + '% (' + (h>=min?'meets':'below') + ' the ' + min + '% minimum)\nMass difference: ' + delta.toFixed(4) + ' Da (' + ppm.toFixed(2) + ' ppm), ' + (Math.abs(ppm)<=tol?'within':'outside') + ' the ' + tol + ' ppm tolerance';
}
if(typeof document!=='undefined'){
 document.getElementById('casBtn').addEventListener('click',()=>{
   document.getElementById('casOut').textContent=casCheck(document.getElementById('cas').value)?'CAS format and check digit are valid.':'CAS format or check digit is invalid.';
 });
 document.getElementById('msBtn').addEventListener('click',()=>{
   const out=document.getElementById('msOut');
   try{ out.textContent=review(...['hplc','minimum','theo','obs','tol'].map(id=>{const v=document.getElementById(id).value.trim();return v===''?NaN:Number(v);})); }
   catch(e){out.textContent=e.message;}
 });
}
if(typeof module!=='undefined') module.exports={casCheck,review};
"""
(docs/"qa.js").write_text(js)
(docs/"SKILL.md").write_text((repo/"SKILL.md").read_text())
(docs/".nojekyll").write_text("")

tok=os.environ["GITHUB_TOKEN"]
def redact(s): return str(s).replace(tok,"[REDACTED]")
def git(*args):
    p=subprocess.run(["git",*args],cwd=repo,text=True,capture_output=True)
    if p.returncode: raise RuntimeError(redact(p.stdout+p.stderr))
    return p.stdout+p.stderr

test=subprocess.run(["node","-e",'const a=require("assert");const q=require("./docs/qa.js");a(q.casCheck("7732-18-5"));a(!q.casCheck("7732-18-6"));a(q.review(99.2,98,1000,1000.02,50).includes("20.00 ppm"));console.log("Pages checks passed")'],cwd=repo,text=True,capture_output=True)
print(test.stdout,test.stderr)
if test.returncode: raise SystemExit(1)

git("add","docs")
git("commit","-m","Add interactive laboratory reagent QA reference")
git("push",f"https://nbkdevs:{tok}@github.com/nbkdevs/lab-reagent-qa-skill.git","main","-q")

def api(method,path,data=None):
    req=urllib.request.Request("https://api.github.com"+path,data=json.dumps(data).encode() if data is not None else None,
      headers={"Authorization":f"Bearer {tok}","Accept":"application/vnd.github+json","Content-Type":"application/json","User-Agent":"nbkdevs"},method=method)
    try:
        with urllib.request.urlopen(req,timeout=30) as r:
            b=r.read().decode()
            return r.status,json.loads(b) if b else {}
    except urllib.error.HTTPError as e:
        return e.code,e.read().decode()

print("Enable Pages:",api("POST","/repos/nbkdevs/lab-reagent-qa-skill/pages",{"source":{"branch":"main","path":"/docs"}}),flush=True)

idx=KIT/"INDEX.md"
t=idx.read_text()
t=re.sub(r"## 9\. Peerlist — Tool A\n.*?(?=## 10\.)","",t,flags=re.S)
head=t.split("## 10. Indie Hackers")[0]
desc="Sage Lab Bench gives Chrome a calm, light appearance inspired by clean analytical laboratories. Deep teal window frames and soft gray-green new tab pages are paired with a subtle molecular pattern. A simple color theme with no code and no data collection."
rest=f"""## 10. Indie Hackers — Tool A
- **Product Name:** Lab Solution Molarity & Dilution Calculator
- **Tagline:** Open-source molarity, dilution & sequence MW toolkit
- **Website URL:** {HOME}
- **GitHub URL:** https://github.com/nbkdevs/lab-molarity-calc
- **Icon:** {SCR}/producthunt-icon-240x240.png
- **Image:** {SCR}/producthunt-gallery-1270x760.png
- **Description:** Lab Solution Molarity & Dilution Calculator is a free, open-source analytical chemistry toolkit for Go, Node.js and Python. It calculates stock concentration and molarity from sample mass, solution volume and molecular weight, works out dilution volumes with C1V1 = C2V2, and estimates molecular weight, net charge and hydropathy from an amino acid sequence. Available as a library and a command-line tool.
- **Post text:** I built a small calculator for repetitive laboratory solution math. These concentration and dilution calculations are often repeated in spreadsheets, so I put them, together with sequence molecular weight and hydropathy estimates, into one dependency-free library and CLI. The source is on GitHub, and I'd welcome feedback from anyone writing scripts for laboratory workflows.
- **Notice:** {DISC}

## 11. Chrome Web Store theme — Sage Lab Bench
- **ZIP:** {KIT}/sage-lab-bench-chrome-theme-1.0.0.zip
- **Name:** Sage Lab Bench
- **Store icon 128×128:** {theme}/images/icon128.png
- **Screenshot 1280×800:** {SCR}/chrome-theme-screenshot-1280x800.png
- **Small promo tile 440×280:** {SCR}/chrome-theme-tile-440x280.png
- **Homepage URL (manifest homepage_url):** {HOME}
- **Official URL / Website:** {HOME}
- **Support URL:** {HOME}
- **Privacy Policy URL:** leave blank
- **Language:** English
- **Category:** Theme
- **Single purpose:** Changes the appearance of the Chrome browser with a sage and teal color theme.
- **Permissions:** None. Only colors and images; no scripts, network requests or data collection.
- **Summary:** {manifest['description']}
- **Description:** {desc}
- **Schedule:** Parent uploads between Dec 31 and Jan 1.

## 12. Excluded / Removed / Not in Order
- **Google Play & AppBrain:** Not in order ($80 tier).
- **NuGet:** Substituted (noindex on new packages).
- **CocoaPods & Snapcraft:** Substituted by GitHub Pages (https://nbkdevs.github.io/lab-reagent-qa-skill/) and Indie Hackers.
- **Open VSX:** Planned – On Hold (namespace unverified).
- **Removed (low-value), do not submit:** ClawHub, Peerlist, libraries.io, npm.io, PyPI Stats.
"""
idx.write_text(head+rest)
lp=KIT/"LISTINGS.md"
l=lp.read_text().replace("## Product Hunt / Peerlist / Indie Hackers","## Product Hunt / Indie Hackers")
l+=f"\n## Chrome Web Store — Sage Lab Bench\n- **Summary:** {manifest['description']}\n- **Description:** {desc}\n- **Homepage / Support:** {HOME}\n"
lp.write_text(l)

url="https://nbkdevs.github.io/lab-reagent-qa-skill/"
result={"status":"Pending Review"}
for i in range(15):
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"}),timeout=15) as r:
            body=r.read().decode()
            m=re.search(r'<a[^>]*href="https://www\.usapeptidedepot\.com/"[^>]*>.*?</a>',body)
            if r.status==200 and m:
                result={"status":"Live","http":r.status,"link":m.group(0)}
                break
    except Exception as e:
        result={"status":"Pending Review","err":str(e)}
    time.sleep(10)
print("GitHub Pages:",json.dumps(result))
(BASE/"_build"/"pages-result.json").write_text(json.dumps(result))
