#!/usr/bin/env python3
"""
Switch the site from test mode to live on www.1lombardstreet.com.

Run once, after the DNS records point at GitHub Pages:
    python3 scripts/launch.py
then commit and push, and set the custom domain + "Enforce HTTPS" in the repo's Pages settings.

What it does:
- lets search engines in: robots meta tags and robots.txt
- adds the CNAME file GitHub Pages uses for the custom domain
- gives 404.html a root <base> so it renders correctly at any depth (e.g. old /post/... links)
"""
import glob, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMAIN = "www.1lombardstreet.com"
REFERENCE = {"v1.html", "producers-map.html", "producers-journey.html"}  # old design versions stay hidden

changed = 0
files = glob.glob(os.path.join(ROOT, "*.html")) + glob.glob(os.path.join(ROOT, "post", "*.html")) + glob.glob(os.path.join(ROOT, "scripts", "templates", "*.html"))
for f in files:
    name = os.path.basename(f)
    s = open(f).read()
    if name in REFERENCE:
        continue
    if 'http-equiv="refresh"' in s:  # forwarding pages for old Wix addresses stay noindex
        continue
    n = s.replace('<meta name="robots" content="noindex, nofollow">', '<meta name="robots" content="index, follow, max-image-preview:large">')
    if name == "404.html" and "<base " not in n:
        n = n.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<base href="/">', 1)
    if n != s:
        open(f, "w").write(n); changed += 1

open(os.path.join(ROOT, "robots.txt"), "w").write(
    "User-agent: *\nAllow: /\nDisallow: /v1.html\nDisallow: /producers-map.html\nDisallow: /producers-journey.html\n\n"
    f"Sitemap: https://{DOMAIN}/sitemap.xml\n")
open(os.path.join(ROOT, "CNAME"), "w").write(DOMAIN + "\n")
print(f"Live mode: {changed} pages opened to search engines, robots.txt and CNAME written.")
