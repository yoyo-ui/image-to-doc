"""Usage: python3 clean.py spec.json out.pdf"""
import json, sys, html
from playwright.sync_api import sync_playwright

spec = json.load(open(sys.argv[1], encoding="utf-8"))
size = "A4 landscape" if spec.get("orientation") == "landscape" else "A4"
w, h = (297, 209) if "landscape" in size else (210, 296)
e = lambda s: html.escape(str(s))

def block(b):
    t = b["type"]
    if t == "banner":
        return f'<div class="ban" dir="auto">{e(b["text"])}</div>'
    if t == "heading":
        n = f'<b>{e(b["number"])}</b>' if "number" in b else ""
        return f'<h2 dir="auto">{n}{e(b["text"])}</h2>'
    if t == "questions":
        dots = '<div class="dots"></div>' if b.get("answer_lines") else ""
        return "".join(f'<div class="q" dir="auto"><i>{i}.</i><span>{e(q)}</span></div>{dots}'
                       for i, q in enumerate(b["items"], b.get("start", 1)))
    if t == "text":
        return f'<p dir="auto">{e(b["text"])}</p>'
    raise SystemExit(f"unknown block type: {t}")

css = f"""@page{{size:{size};margin:0}}body{{margin:0;font-family:Poppins,'DejaVu Sans';font-size:11.5pt;-webkit-print-color-adjust:exact}}
section{{width:{w}mm;height:{h}mm;box-sizing:border-box;padding:16mm 17mm;position:relative;overflow:hidden;break-after:page}}
.ban{{background:#ee1c25;color:#fff;font-weight:700;font-size:18pt;text-align:center;border-radius:6mm;padding:2mm;margin-bottom:8mm}}
h2{{color:#e4097e;font-size:13pt;margin:6mm 0 3mm}}h2 b{{background:#2fc14a;color:#fff;padding:0 2mm;margin-inline-end:2mm}}
.q{{display:flex;gap:2mm;margin-bottom:2mm}}.q i{{font-style:normal;font-weight:700;min-width:7mm}}
.dots{{border-bottom:.4mm dotted #999;height:6mm;margin-bottom:4mm}}
footer{{position:absolute;bottom:8mm;left:17mm;right:17mm;border-top:.3mm solid #ccc;display:flex;justify-content:space-between;font-size:9pt;color:#666}}"""
src = e(spec.get("source", ""))
doc = f'<meta charset="utf-8"><style>{css}</style>' + "".join(
    f'<section>{"".join(map(block, p))}<footer><span dir="auto">{src}</span><span>{n}</span></footer></section>'
    for n, p in enumerate(spec["pages"], 1))

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.set_content(doc)
    page.evaluate("document.fonts.ready")
    over = page.evaluate("[...document.querySelectorAll('section')].flatMap((s,i)=>s.scrollHeight>s.clientHeight+1?[i+1]:[])")
    if over:
        print("WARNING: overflow on pages", over)
    page.pdf(path=sys.argv[2], prefer_css_page_size=True, print_background=True)
    browser.close()
