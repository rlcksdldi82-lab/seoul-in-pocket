#!/usr/bin/env python3
"""How long the prose runs on a 393px phone, and which blocks end on a stub line.

    python3 measure_flow.py <root> [label]

`root` is the directory to serve ('.' for the current build, a worktree of HEAD for
the baseline). Prints page height, prose line count, and every paragraph whose last
line holds one or two words (one to four glyphs in Chinese).
"""
import http.server
import os
import socketserver
import sys
import threading
import pathlib

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
LABEL = sys.argv[2] if len(sys.argv) > 2 else ROOT.name
os.chdir(ROOT)

PAGES = ['/itinerary/3-days/', '/guides/', '/guides/tax-refund/',
         '/guides/airport-exchange/', '/guides/palace-hours/', '/guides/last-train/']


class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


class S(socketserver.TCPServer):
    allow_reuse_address = True


PORT = int(sys.argv[3]) if len(sys.argv) > 3 else 8931
WIDTH = int(sys.argv[4]) if len(sys.argv) > 4 else 393
httpd = S(('127.0.0.1', PORT), Q)
threading.Thread(target=httpd.serve_forever, daemon=True).start()

JS = r"""() => {
  const sel = '.g-wrap p, body.guide .hero p, .g-wrap .g-tl-body p, .g-wrap .g-day-sub';
  const out = {h: document.documentElement.scrollHeight, stubs: [], blocks: 0, lines: 0};
  const rng = document.createRange();
  document.querySelectorAll(sel).forEach(el => {
    rng.selectNodeContents(el);
    const rects = Array.from(rng.getClientRects()).filter(x => x.width > 1 && x.height > 1);
    if (!rects.length) return;
    const rows = [];
    rects.forEach(x => {
      const top = Math.round(x.top);
      const last = rows[rows.length - 1];
      if (last && Math.abs(last.top - top) <= 3) {
        last.l = Math.min(last.l, x.left); last.r = Math.max(last.r, x.right);
      } else rows.push({top, l: x.left, r: x.right});
    });
    out.blocks++;
    out.lines += rows.length;
    if (rows.length < 2) return;
    const lastTop = rows[rows.length - 1].top;
    const cjk = document.documentElement.lang.startsWith('zh');
    // count the words (or glyphs) that sit on the last line
    let n = 0;
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    let node;
    const tmp = document.createRange();
    while ((node = walker.nextNode())) {
      const text = node.textContent;
      if (cjk) {
        for (let i = 0; i < text.length; i++) {
          if (/[\u3000-\u9fff\uff00-\uffef]/.test(text[i]) && !/[\uff00-\uffef]/.test(text[i])) {
            tmp.setStart(node, i); tmp.setEnd(node, i + 1);
            const r = tmp.getBoundingClientRect();
            if (r.width > 0 && Math.abs(r.top - lastTop) <= 3) n++;
          }
        }
        continue;
      }
      let i = 0;
      while (i < text.length) {
        while (i < text.length && /\s/.test(text[i])) i++;
        let j = i;
        while (j < text.length && !/\s/.test(text[j])) j++;
        if (j > i) {
          tmp.setStart(node, i); tmp.setEnd(node, j);
          const r = tmp.getBoundingClientRect();
          if (r.width > 0 && Math.abs(r.top - lastTop) <= 3) n++;
        }
        i = j;
      }
    }
    const limit = cjk ? 4 : 2;
    if (n <= limit) {
      out.stubs.push({n, rows: rows.length, cjk,
                      txt: (el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 80)});
    }
  });
  return out;
}"""

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/workspace/tmp/pwbrowsers/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell')
    total = 0
    total_lines = 0
    for path in PAGES:
        for lang in ['en', 'zh']:
            ctx = b.new_context(viewport={'width': WIDTH, 'height': 851}, device_scale_factor=2)
            if lang == 'zh':
                ctx.add_init_script("try{localStorage.setItem('sip_lang','zh')}catch(e){}")
            pg = ctx.new_page()
            pg.goto('http://127.0.0.1:%d%s' % (PORT, path), wait_until='load')
            pg.wait_for_timeout(900)
            d = pg.evaluate(JS)
            total += len(d['stubs'])
            total_lines += d['lines']
            print('%-8s %-28s %s@%d  height=%5d prose_lines=%4d stubs=%d'
                  % (LABEL, path, lang, WIDTH, d['h'], d['lines'], len(d['stubs'])))
            for s in d['stubs']:
                print('     stub %dw rows=%d  %s' % (s['n'], s['rows'], s['txt']))
            ctx.close()
    b.close()
httpd.shutdown()
print('%s TOTAL prose lines %d, stubs %d' % (LABEL, total_lines, total))
