#!/usr/bin/env python3
"""
Builds llms-full.txt: the whole site as plain text for AI assistants (ChatGPT, Claude, Perplexity, Gemini and others).

llms.txt is the short summary; llms-full.txt is every page's real content, with menus, prices and FAQs,
read straight from the built pages so it never drifts from what visitors see.

    python3 scripts/llms_full.py

Runs automatically with the journal workflow. Only the Python standard library is needed.
"""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.1lombardstreet.com/"
PAGES = ["index", "menus", "whats-on", "fridays", "bottomless-brunch", "sunday-lunch", "christmas", "private-dining",
         "exclusive-hire", "weddings", "our-story", "visit", "gift-cards", "loyalty"]


def absolute(href):
    if href.startswith(("http", "mailto:", "tel:")):
        return href
    if href.startswith("#"):
        return ""
    return SITE + href.lstrip("./")


def text(t):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t))).strip()


def price(p):
    p = re.sub(r"(\d+\.\d)(?!\d)", r"\g<1>0", text(p))   # 7.5 -> 7.50
    if re.search(r"\d+ for \d", p):                             # "3 for 18 / 6 for 27"
        return re.sub(r"(\d+) for (\d)", r"\1 for £\2", p)
    return ("£" + p) if re.match(r"\d", p) else p


def page_text(name):
    s = open(os.path.join(ROOT, name + ".html")).read()
    title = text(re.search(r"<title>(.*?)</title>", s, re.S).group(1))
    desc = html.unescape(re.search(r'<meta name="description" content="(.*?)"', s, re.S).group(1))
    m = re.search(r"<main.*?</main>", s, re.S).group(0)
    m = re.sub(r"<(svg|script|style|form|video|select|button)\b.*?</\1>", "", m, flags=re.S)
    m = re.sub(r"<img\b[^>]*>", "", m)
    m = re.sub(r'<div class="ticker".*?</div>\s*</div>', "", m, flags=re.S)

    def dish(d):
        name_, p, desc_ = text(d.group(1)), price(d.group(2)), text(d.group(3) or "")
        return "\n- " + name_ + (f" ({p})" if p else "") + (f": {desc_}" if desc_ else "") + "\n"
    m = re.sub(r'<div class="dish"><b>(.*?)</b><span class="p">(.*?)</span>(?:<small>(.*?)</small>)?</div>', dish, m, flags=re.S)
    m = re.sub(r'<details class="faq-item"><summary><h3>(.*?)</h3></summary><p>(.*?)</p></details>',
               lambda d: f"\n\nQ: {text(d.group(1))}\nA: {text(d.group(2))}\n", m, flags=re.S)

    def link(a):
        url, label = absolute(a.group(1)), text(a.group(2))
        if not label:
            return " "
        return f" [{label}]({url}) " if url and not url.startswith(("tel:", "mailto:")) else f" {label} "
    m = re.sub(r'<a\b[^>]*href="([^"]*)"[^>]*>(.*?)</a>', link, m, flags=re.S)
    for tag, mark in (("h1", "## "), ("h2", "### "), ("h3", "#### ")):
        m = re.sub(rf"<{tag}\b[^>]*>(.*?)</{tag}>", lambda h, mark=mark: f"\n\n{mark}{text(h.group(1))}\n\n", m, flags=re.S)
    m = re.sub(r"<li\b[^>]*>", "\n- ", m)
    m = re.sub(r"</(p|div|section|li|ul|ol|tr|figure|details|summary|article|aside)>|<br\s*/?>", "\n", m)
    m = html.unescape(re.sub(r"<[^>]+>", " ", m))
    lines = [re.sub(r"[ \t]+", " ", l).strip() for l in m.split("\n")]
    out, blank = [], False
    for l in lines:
        if not l:
            blank = True
            continue
        if blank and out and not (l.startswith("- ") and out[-1].startswith("- ")):
            out.append("")
        out.append(l); blank = False
    url = SITE + ("" if name == "index" else name)
    return f"# {title}\nURL: {url}\nSummary: {desc}\n\n" + "\n".join(out).strip() + "\n"


def main():
    short = open(os.path.join(ROOT, "llms.txt")).read().split("\n## Pages")[0].strip()
    parts = [short, "This file is the full text of 1lombardstreet.com. Prices are in pounds sterling and were correct when the page was last updated; menus change with the seasons.",]
    parts += [page_text(p) for p in PAGES if os.path.exists(os.path.join(ROOT, p + ".html"))]
    data = os.path.join(ROOT, "data", "journal.json")
    if os.path.exists(data):
        posts = sorted(json.load(open(data)), key=lambda p: p["date"], reverse=True)
        if posts:
            parts.append("# Journal\n" + "\n".join(f"- [{html.unescape(p['title'])}]({SITE}post/{p['slug']}) ({p['date']}): {html.unescape(p['summary'])}" for p in posts))
    open(os.path.join(ROOT, "llms-full.txt"), "w").write("\n\n---\n\n".join(parts) + "\n")
    print("llms-full.txt written,", sum(len(p) for p in parts) // 1024, "KB")


if __name__ == "__main__":
    main()
