#!/usr/bin/env python3
"""
Adds Google Tag Manager (GTM-5ZKX4Q6), Google Consent Mode v2 defaults and the cookie banner to every page.
Safe to re-run: pages that already have the tracking block are skipped.
Run from anywhere, then commit and push. New page templates (scripts/templates) are covered too.
"""
import glob, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GTM = "GTM-5ZKX4Q6"
SKIP = {"v1.html", "producers-map.html", "producers-journey.html"}  # old design versions, hidden from search

HEAD = """<!-- Tracking: consent defaults + Google Tag Manager -->
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}
gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',functionality_storage:'granted',security_storage:'granted',wait_for_update:500});
try{var c=JSON.parse(localStorage.getItem('l1_consent')||'null');if(c&&c.v===1&&Date.now()-c.t<15552000000){gtag('consent','update',{analytics_storage:c.a?'granted':'denied',ad_storage:c.m?'granted':'denied',ad_user_data:c.m?'granted':'denied',ad_personalization:c.m?'granted':'denied'})}}catch(e){}</script>
<script>if(/(^|\\.)1lombardstreet\\.com$/.test(location.hostname)){(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f)})(window,document,'script','dataLayer','%s')}</script>
<!-- End tracking -->
""" % GTM

BODY = """<!-- Google Tag Manager (noscript) --><noscript><iframe src="https://www.googletagmanager.com/ns.html?id=%s" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript><!-- End Google Tag Manager (noscript) -->
""" % GTM

BANNER = """<div class="cc" id="cc" role="dialog" aria-labelledby="cc-t" hidden>
  <div class="cc-main">
    <p class="cc-t" id="cc-t">Cookies</p>
    <p class="cc-p">We use cookies for analytics and to measure our ads. You can accept, reject or choose.</p>
    <div class="cc-b"><button type="button" class="cc-btn" data-cc="reject">Reject all</button><button type="button" class="cc-btn" data-cc="choose">Choose</button><button type="button" class="cc-btn cc-go" data-cc="accept">Accept all</button></div>
  </div>
  <div class="cc-pref" hidden>
    <p class="cc-t">Your choices</p>
    <label class="cc-row"><span><b>Essential</b><i>Needed for the website to work. Always on.</i></span><input type="checkbox" checked disabled></label>
    <label class="cc-row"><span><b>Analytics</b><i>Google Analytics, so we can see which pages are used.</i></span><input type="checkbox" id="cc-a"></label>
    <label class="cc-row"><span><b>Marketing</b><i>Meta (Facebook and Instagram) and Google Ads measurement for our advertising.</i></span><input type="checkbox" id="cc-m"></label>
    <div class="cc-b"><button type="button" class="cc-btn" data-cc="back">Back</button><button type="button" class="cc-btn cc-go" data-cc="save">Save choices</button></div>
  </div>
</div>
"""

COOKIE_LINK = '<button type="button" class="cc-link" data-cc-open>Cookie settings</button>'

def patch(path):
    s = open(path, encoding="utf8").read()
    if "l1_consent" in s or 'http-equiv="refresh"' in s or "<head>" not in s or "</body>" not in s:
        return False
    # after the charset meta, which must stay within the first 1024 bytes
    m = re.search(r'<meta charset="[^"]*">\n?', s)
    if not m:
        return False
    s = s[:m.end()] + HEAD + s[m.end():]
    s = re.sub(r"(<body[^>]*>)\n?", lambda m: m.group(1) + "\n" + BODY, s, count=1)
    # banner goes before site.js so the script can find it
    m2 = re.search(r'<script src="[^"]*site\.js[^"]*"></script>', s)
    s = s[:m2.start()] + BANNER + s[m2.start():] if m2 else s.replace("</body>", BANNER + "</body>", 1)
    s = re.sub(r"(Tipping Policy</a>)", r"\1" + COOKIE_LINK, s, count=1)
    open(path, "w", encoding="utf8").write(s)
    return True

files = glob.glob(os.path.join(ROOT, "*.html")) + glob.glob(os.path.join(ROOT, "post", "*.html")) + glob.glob(os.path.join(ROOT, "scripts", "templates", "*.html"))
n = 0
for f in sorted(files):
    if os.path.basename(f) in SKIP:
        continue
    if patch(f):
        n += 1
print("pages updated:", n)
