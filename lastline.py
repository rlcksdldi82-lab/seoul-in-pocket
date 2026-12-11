#!/usr/bin/env python3
"""Read the real last line of every prose block on a page.

    python3 lastline.py /guides/last-train/ en 393 [port]

Prints one line per block: the line count and the exact text of the last line, so a
one- or two-word stub is visible as text and not as a guess about widths.
"""
import http.server
import os
import socketserver
import sys
import threading
import pathlib

from playwright.sync_api import sync_playwright

os.chdir(pathlib.Path(__file__).resolve().parent)
path, lang, width = sys.argv[1], sys.argv[2], int(sys.argv[3])
port = int(sys.argv[4]) if len(sys.argv) > 4 else 9011


class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


class S(socketserver.TCPServer):
    allow_reuse_address = True


httpd = S(('127.0.0.1', port), Q)
threading.Thread(target=httpd.serve_forever, daemon=True).start()

JS = r"""() => {
  const sel = '.g-wrap p, body.guide .hero p, .g-wrap .g-tl-body p, .g-wrap .g-day-sub';
  const out = [];
  document.querySelectorAll(sel).forEach(el => {
    const rng = document.createRange();
    const lines = [];   // [{top, text}]
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    let node;
    while ((node = walker.nextNode())) {
      const t = node.textContent;
      for (let i = 0; i < t.length; i++) {
        if (/\s/.test(t[i])) continue;
        rng.setStart(node, i + 1); rng.setEnd(node, i + 1);
        const r = rng.getBoundingClientRect();
        if (!r.width && !r.height) continue;
        const top = Math.round(r.top);
        const l = lines[lines.length - 1];
        if (l && Math.abs(l.top - top) <= 3) l.text += t[i];
        else lines.push({top, text: t[i]});
      }
    }
    if (lines.length < 2) return;
    out.push({rows: lines.length, last: lines[lines.length - 1].text,
              full: (el.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 70)});
  });
  return out;
}"""

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/workspace/tmp/pwbrowsers/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell')
    ctx = b.new_context(viewport={'width': width, 'height': 851})
    if lang == 'zh':
        ctx.add_init_script("try{localStorage.setItem('sip_lang','zh')}catch(e){}")
    if len(sys.argv) > 5:
        ctx.add_init_script("try{localStorage.setItem('sip_scale','1')}catch(e){}")
    pg = ctx.new_page()
    pg.goto('http://127.0.0.1:%d%s' % (port, path), wait_until='load')
    pg.wait_for_timeout(800)
    if len(sys.argv) > 5:
        pg.add_style_tag(content='html{font-size:%s !important}' % sys.argv[5])
        pg.wait_for_timeout(300)
    for row in pg.evaluate(JS):
        print('%2d  %-24s | %s' % (row['rows'], row['last'], row['full']))
    b.close()
httpd.shutdown()
