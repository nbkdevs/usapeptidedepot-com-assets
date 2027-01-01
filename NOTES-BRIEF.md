# Peptide bulk softrank order (Dec 31, 2026) — shared brief for all 5 sites

Nazzal sold a package: 35 + 5 complimentary = 40 high-authority links per site, about 5 days. Approval to build AND publish is given (relayed Dec 31 3:57 PM PKT). No new account sign-ups.
Sites: usapeptidedepot.com, peptidescostarica.net, peptidoscolombia.co, peptides.co.cr, retatrutidecostarica.com. Each site has its own executor and folder /workspace/softrank/peptides-bulk/<domain>/.

## First
Load skill `softrank-playbook`. Use as templates: /workspace/softrank/dec28-batch/ (BUILD-BRIEF.md, PUBLISH-BRIEF.md, publish_site.py, UPLOAD-CHECKLIST.md, builds/waterdamagecoppelltx/), /workspace/softrank/futbol11/ (_build/publish_futbol11.py, browser-kits/INDEX.md, LISTINGS.md) and /workspace/softrank/peptidospty/ (lab-neutral peptide tools: HF reconstitution calculator, Edge MW calculator, Docker cold-chain log — reuse ideas/code but give every package a DIFFERENT name, UI text and feature twist so nothing is a clone).

## Tracking sheet
Spreadsheet 1sbFX5cbo1PEu9Qz3tza3flIhing32hlx8tbFqilNWY8 (user-Google-sheets connector), one tab per site named by domain. Rows 2-41 = the 40 platforms with columns A #, B Website/Platform, C Domain, D Link type, E Anchor type, F DA, G DR, H Dofollow/Nofollow. ADD headers I "Item URL", J "Status" (Live / Pending Review / Kit Ready / Planned / Substituted / Not in order), K "Target page / anchor / notes" on YOUR tab only, and fill your rows. Never touch other tabs or header columns A-H values (you may append substitute rows 42+). The original sample sheet 1-U7gAM5XrDvzp9TNPUByd8zML1bViFYkvrLluWr8w6c must never be edited.

## Platform rules (standing rules from Nazzal override the sample list)
- Google Play (row 1) and AppBrain (row 40): Not in order (Play is only for $100 tier) — mark "Not in order".
- Chrome Web Store theme (row 2): Nazzal's standing rule is to skip Chrome themes — mark "Planned – awaiting Nazzal" (do not build).
- NuGet (row 28): excluded (noindex on new packages) — mark "Substituted".
- Substitutes to reach 40 (append rows 42+ with DA/DR from /workspace/softrank/dec28-batch sheets or Nazzal's template 15tHLYGYti2wfRcylyvgeMn9-WQIaOm2tw0Qw8g2kt-M): Indie Hackers, Peerlist, ClawHub, libraries.io, npm.io, PyPI Stats, Smithery if possible.
- Amazon: ONE Flutter app gives all 11 locale rows (log each locale URL /gp/product/<ASIN>).
- Auto-derived rows (fill once parent is live): docs.rs (from crates), jsDelivr + UNPKG (from npm: https://www.jsdelivr.com/package/npm/<name>, https://unpkg.com/browse/<name>/), RubyDoc.info (https://www.rubydoc.info/gems/<name>), libraries.io, npm.io, PyPI Stats.
- Go Packages: publish a Go module in a GitHub repo (pkg.go.dev page appears after `GOPROXY=proxy.golang.org go list -m github.com/nbkdevs/<repo>@v1.0.0`).
- CocoaPods and Snapcraft: only if an existing account/token is already on the box; otherwise mark "Planned – needs account" and report it. Do not sign up.
- Open VSX: On Hold (namespace unverified) unless it works with existing token.
- Browser-only platforms (Edge, Firefox, Amazon, Product Hunt, Peerlist, Indie Hackers, GitLab, Bitbucket, Codeberg, SourceForge, Packagist submit, VS Code Marketplace): do NOT submit; prepare complete kits in <folder>/browser-kits/ with INDEX.md in the futbol11 format (exact field values, file paths, Spanish/English listing copy, Edge certification notes, char limits respected: Edge short desc <=132, AMO slug <=30, Peerlist tagline <=60). The parent submits them in the browser, paced.

## Tools: 5 different genuinely useful, lab-neutral tools per site (A-E mapping like Dec 28)
A: GitHub, npm (+jsDelivr/UNPKG/npm.io), PyPI (+PyPI Stats/libraries.io), Go module, Product Hunt, Peerlist, Indie Hackers, GitLab mirror — homepage.
B: Firefox ext, Amazon Flutter app, HF static Space, Bitbucket mirror — homepage.
C: crates.io (+docs.rs), pub.dev, VS Code ext, Codeberg mirror — an important inner page (category/COA/lab-testing page).
D: RubyGems (+RubyDoc), Packagist (brand vendor), Docker Hub (iamnazzal/), Edge ext (privacy = site privacy page), SourceForge kit — an important inner page.
E: ClawHub SKILL.md (+Smithery if possible) — homepage.
Tool ideas (lab-neutral only): reconstitution/concentration & dilution calculator, molarity/MW from sequence, cold-chain 2–8 °C log & excursion checker, lyophilized storage/stability planner, COA/lot record verifier (purity %, HPLC/MS fields), lab inventory & expiry tracker, peptide solubility helper, unit converter (mg/µg/IU-free), label/batch QR generator, order bulk-discount calculator if the site has tiered pricing. Vary across the 5 sites.

## LEGAL / POLICY GUARDRAIL (critical — accounts are shared with all clients)
- No human/animal dosing, injection, protocols, weight-loss, bodybuilding or medical claims; no "dose/dosis/dosage" in a dosing sense.
- Never name GLP-1 or unapproved drugs (retatrutide, tirzepatide, semaglutide, cagrilintide, etc.) in any package/app/listing/README text, package names, or titles — even for retatrutidecostarica.com (the URL itself only appears in homepage/URL fields and the single anchor link).
- Disclaimer in every asset: "For laboratory research use only. Not medical advice." (Spanish: "Solo para uso en laboratorio e investigación. No es consejo médico.")
- Store listings read as general lab/chemistry utilities; extension descriptions never mention the site; Amazon descriptions contain no URL.
- Avoid the word "peptide" in Amazon/Edge/Firefox TITLES where possible (use "Lab", "Vial", "Solution", "Molecular" wording) to reduce review flags; it's fine in package READMEs.

## Links & anchors
- Language = the site's language (crawl it). One exact anchor per target page, used consistently (e.g. English "research peptides USA" / Spanish "péptidos en Costa Rica"). Max 3-4 links per non-GitHub page: target, own GitHub repo, 1-2 live siblings. No orphans, no link-everything. Count one row per domain.
- Don't link to unimportant pages. Verify the site link (and rel) on every live page before marking Live.

## Pacing (Nazzal rule: distinct names, intervals on big sites)
- Build & test everything first. Then publish CLI registries with your site's START OFFSET (given in your prompt) and at least 10 minutes between two pushes to the same registry from you. If a registry rate-limits or flags, stop that registry, record, continue others.
- GitHub: create your repos spaced >= 5 min apart.

## Publishing (Shell, env tokens; never print them)
GitHub nbkdevs via https://nbkdevs:${GITHUB_TOKEN}@github.com/... (GH_TOKEN invalid; GITHUB_TOKEN expires 2027-01-06), git -c user.name="NBK Devs" with email from earlier commits. npm, PyPI, crates.io, pub.dev, RubyGems, Docker Hub via /workspace/softrank/tools/ocipush (DOCKERHUB_USER=iamnazzal), HF (iamnazzal), ClawHub (nbkdevs, /home/box/.local/bin/clawhub). `source /home/box/env.sh`. Flutter /workspace/tools/flutter, Android SDK /home/box/sdk/android, JDK /home/box/sdk/jdk-17.0.21+9, new keystore in /home/box/keystores, ARM-only small APK (see /workspace/softrank/dec28-batch/apk-rebuild/rebuild-amazon.sh). Python zipfile instead of zip; npx @vscode/vsce for VSIX. No internal paths or "softrank" in public text/commits.

## Report back
Site summary, target pages + anchors, 5 tools, every live URL with status, kit INDEX.md path, what's blocked, rows filled on the sheet. Also write <folder>/STATUS.md.

## Update from Nazzal (Dec 31, 3:59 PM)
Keep usage lean: no long exploration, no redundant checks (crawl only homepage + a few key pages; one verification per published page). Relevance first: every asset and link must genuinely fit the site's topic. No spam or mass low-value submissions. Use proper internal linking and anchor distribution: dofollow platforms get the main exact anchor, nofollow ones get natural variations; 1-2 site links per listing; spread target pages roughly 45% homepage, the rest across 2-3 important inner pages.

## Nazzal's answers (Dec 31, 4:07 PM) — override earlier sections
- CocoaPods and Snapcraft: skip, never sign up; mark "Substituted".
- Chrome Web Store theme: YES, build one per site (a tasteful lab-themed colour theme; theme manifest homepage_url = site homepage). Kit only; the parent uploads.
- Chrome, Firefox and Edge submissions are spread across Dec 31 and Jan 1 at random times by the parent — just prepare kits.
- Do NOT use as substitutes: ClawHub, libraries.io, npm.io-style aggregators, PyPI Stats, Peerlist (Nazzal removed them as low-value). Mark those "Removed – low value" if present.
- Prefer stronger, relevant substitutes that exist with current accounts/tokens: Read the Docs (docs site for a package, built from the GitHub repo), GitHub Pages (project page for the tool at nbkdevs.github.io/<repo>), Indie Hackers (kit), Hugging Face Dataset or second Space only if genuinely useful, CodePen/Kaggle only if an account already exists. Keep lean and relevance-first; fewer strong links beats filler.
- Tool E: if ClawHub is dropped, publish Tool E as a GitHub Pages docs/reference site or Read the Docs project instead.
