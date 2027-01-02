import json, os, sys, html
from playwright.sync_api import sync_playwright
# uso: python3 render.py chat.json out.png
# JSON: {"contact": nome in alto, "date": "26 dicembre 2026", "messages": [{"from": "me"|"them", "time": "22:07", "text": "..."}]}
# "me" = proprietario del telefono (bolle verdi a destra)
c = json.load(open(sys.argv[1]))
def bubble(m):
    side = "me" if m["from"] == "me" else "them"
    tick = ' <span class="tick">✓✓</span>' if side == "me" else ""
    return f'<div class="row {side}"><div class="b {side}">{html.escape(m["text"])}<span class="t">{m["time"]}{tick}</span></div></div>'
body = "".join(bubble(m) for m in c["messages"])
page = f"""<html><head><meta charset="utf-8"><style>
body{{margin:0;width:390px;font-family:Roboto,'Noto Color Emoji',sans-serif}}
.top{{background:#075e54;color:#fff;padding:10px 12px;display:flex;align-items:center;gap:10px}}
.av{{width:38px;height:38px;border-radius:50%;background:#9bb;display:flex;align-items:center;justify-content:center;font-weight:700;color:#fff}}
.name{{font-size:17px;font-weight:500}} .sub{{font-size:12px;opacity:.8}}
.chat{{background:#ece5dd;padding:12px 10px 16px}}
.day{{text-align:center;margin:4px 0 10px}} .day span{{background:#e1f2fb;color:#555;font-size:12px;padding:4px 10px;border-radius:8px}}
.row{{display:flex;margin:3px 0}} .row.me{{justify-content:flex-end}}
.b{{max-width:78%;padding:6px 9px 6px;border-radius:8px;font-size:15px;line-height:1.3;box-shadow:0 1px .5px rgba(0,0,0,.13)}}
.b.me{{background:#dcf8c6}} .b.them{{background:#fff}}
.t{{font-size:11px;color:#888;margin-left:8px;float:right;margin-top:6px}} .tick{{color:#4fc3f7}}
</style></head><body><div class="top"><div class="av">{c['contact'][0]}</div><div><div class="name">{html.escape(c['contact'])}</div></div></div>
<div class="chat"><div class="day"><span>{c['date']}</span></div>{body}</div></body></html>"""
with sync_playwright() as p:
    chrome = "/usr/bin/google-chrome"  # se non c'è usa il Chromium di Playwright
    b = p.chromium.launch(executable_path=chrome) if os.path.exists(chrome) else p.chromium.launch()
    pg = b.new_page(viewport={"width":390,"height":200}, device_scale_factor=3)
    pg.set_content(page); pg.screenshot(path=sys.argv[2], full_page=True); b.close()
