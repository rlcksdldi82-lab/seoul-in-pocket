#!/usr/bin/env python3
"""Build the category / map / about / privacy pages from index.html.

index.html stays the single source of truth for the 101 picks (the daily 07:30 link
check reads it), so every other page is generated from it. Run this again after any
edit to index.html:

    python3 build_pages.py
"""
import re
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent
INDEX = (ROOT / 'index.html').read_text(encoding='utf-8')
SITE = 'https://seoulinpocket.com'
OG_IMAGE = 'https://images.unsplash.com/photo-1540039155733-5bb30b53aa14?auto=format&fit=crop&w=1200&q=80'

# The opening <html> tag is taken from index.html, so the seasonal switch
# (data-season="holiday") lives in exactly one file and is copied into every
# generated page. Revert it there and all pages follow.
HTML_TAG = re.search(r'<!DOCTYPE html>\s*(<html[^>]*>)', INDEX, re.I).group(1)

CARD_RE = re.compile(r'    <a class="spot-card[^"]*"[^>]*>.*?\n    </a>', re.S)
SEO_RE = re.compile(r'  <!-- SEO:BEGIN -->.*?  <!-- SEO:END -->', re.S)
HERO_RE = re.compile(r'  <section class="hero" id="top">.*?  </section>', re.S)

CATEGORIES = {
    'kbeauty': '/beauty',
    'kpop': '/kpop',
    'cafe': '/food',
    'stay': '/stays',
    'ticket': '/tickets',
}

PAGES = [
    dict(
        slug='beauty', cat='kbeauty', chip='kbeauty',
        title='K-Beauty in Seoul — clinics, hair salons & personal colour | Seoul in Pocket',
        title_zh='首尔医美美妆 — 皮肤科、发廊与个人色彩诊断 | Seoul in Pocket',
        desc='Skin clinics, hair salons and personal-colour studios in Seoul that treat foreign visitors well — '
             'English-speaking desks, same price as locals, every card opening the real Creatrip or Klook page.',
        h1_en=('Clinics, salons, <em>skin by skin</em>.', 'Clinics, salons, <em>skin by skin</em>.'),
        h1_zh=('诊所、沙龙，<em>一项一项来</em>。', '诊所、沙龙，<em>一项一项来</em>。'),
        n_en='K-Beauty', n_zh='医美美妆',
        lede_en='Skin clinics, hair salons and personal-colour studios we send friends to — English-friendly desks and the same price locals pay.',
        lede_zh='我们会推荐给朋友的皮肤科、发廊与个人色彩工作室 —— 有外语服务台，与本地人同价。',
        list_en='K-Beauty in Seoul', list_zh='首尔的医美美妆',
    ),
    dict(
        slug='kpop', cat='kpop', chip='kpop',
        title='K-Pop in Seoul — dance classes, hanbok & music-show studios | Seoul in Pocket',
        title_zh='首尔 K-Pop — 舞蹈课、韩服与音乐节目工作室 | Seoul in Pocket',
        desc='K-pop dance classes with a video, hanbok rentals near Gyeongbokgung and the Seoul studios that run '
             'music-show recordings — verified booking links on Creatrip and Klook.',
        h1_en=('K-Pop, <em>in one day</em>.', 'K-Pop, <em>in one day</em>.'),
        h1_zh=('K-Pop，<em>一天就能玩到</em>。', 'K-Pop，<em>一天就能玩到</em>。'),
        n_en='K-Pop', n_zh='K-Pop 打卡',
        lede_en='Dance classes with a video, hanbok by the palace gate and the studios where the music shows are filmed.',
        lede_zh='带视频的舞蹈课、宫门旁的韩服店，还有音乐节目录制的演播室。',
        list_en='K-Pop in Seoul', list_zh='首尔的 K-Pop',
    ),
    dict(
        slug='food', cat='cafe', chip='cafe',
        title='Food & cafés in Seoul — chicken, ginseng soup, hanok tea houses | Seoul in Pocket',
        title_zh='首尔美食与咖啡 — 炸鸡、参鸡汤与韩屋茶室 | Seoul in Pocket',
        desc='Where we actually eat in Seoul: fried chicken delivered to your hotel, ginseng chicken soup in Seochon, '
             'toast at 7am in Myeongdong and tea in a 100-year-old hanok.',
        h1_en=('Eat like <em>a local</em>.', 'Eat like <em>a local</em>.'),
        h1_zh=('像<em>本地人</em>一样吃。', '像<em>本地人</em>一样吃。'),
        n_en='Food & Cafés', n_zh='美食咖啡',
        lede_en='Chicken that reaches your hotel, ginseng soup in Seochon, toast at 7am and tea in a hundred-year-old hanok.',
        lede_zh='送到酒店的炸鸡、西村的参鸡汤、早上七点的吐司，还有百年韩屋里的茶。',
        list_en='Food & cafés', list_zh='美食与咖啡',
    ),
    dict(
        slug='stays', cat='stay', chip='stay',
        title='Hanok stays & hotels in Seoul — Bukchon to Gangnam | Seoul in Pocket',
        title_zh='首尔韩屋与住宿 — 从北村到江南的酒店 | Seoul in Pocket',
        desc='Hanok guesthouses in Bukchon, five-star towers in Gangnam and quiet rooms near the airport bus — '
             'each card opens the live rate on Creatrip, Klook or Trip.com.',
        h1_en=('Sleep in a <em>hanok</em>.', 'Sleep in a <em>hanok</em>.'),
        h1_zh=('睡进<em>韩屋</em>里。', '睡进<em>韩屋</em>里。'),
        n_en='Hanok & Stays', n_zh='韩屋住宿',
        lede_en='Hanok guesthouses in Bukchon, five-star towers in Gangnam and the rooms closest to the airport bus.',
        lede_zh='北村的韩屋民宿、江南的五星塔楼，以及离机场大巴最近的房间。',
        list_en='Hanok & stays', list_zh='韩屋与住宿',
    ),
    dict(
        slug='tickets', cat='ticket', chip='ticket',
        title='Seoul tickets & tours — palaces, airport trains, theme parks | Seoul in Pocket',
        title_zh='首尔门票与一日游 — 宫殿、机场快线、主题乐园 | Seoul in Pocket',
        desc='Gyeongbokgung admission, the AREX airport train, Lotte World, DMZ and day tours that leave from Seoul — '
             'every card opens the real Klook, Trip.com or Creatrip product page.',
        h1_en=('Skip the <em>queue</em>.', 'Skip the <em>queue</em>.'),
        h1_zh=('不用<em>排队</em>。', '不用<em>排队</em>。'),
        n_en='Tickets & Tours', n_zh='门票与一日游',
        lede_en='Palace tickets, the airport train, theme parks and day tours that leave from Seoul Station.',
        lede_zh='宫殿门票、机场快线、主题乐园，以及从首尔站出发的一日游。',
        list_en='Tickets & tours', list_zh='门票与一日游',
    ),
    dict(
        slug='deals', cat='deals', chip='deals',
        title='Seoul deals — discounted stays, tickets and clinics | Seoul in Pocket',
        title_zh='首尔优惠 — 本周折扣住宿、门票与诊所 | Seoul in Pocket',
        desc='Picks with a struck-through price or a partner discount right now — Seoul stays, tickets, clinics and '
             'tours, with the real booking link on Creatrip, Klook or Trip.com.',
        h1_en=('This week&rsquo;s <em>deals</em>.', 'This week&rsquo;s <em>deals</em>.'),
        h1_zh=('本周<em>优惠</em>。', '本周<em>优惠</em>。'),
        n_en='Deals', n_zh='优惠',
        lede_en='Only the picks that carry a struck-through price or a partner discount this week.',
        lede_zh='只保留本周有划线价或合作方折扣的推荐。',
        list_en='Deals this week', list_zh='本周优惠',
    ),
]

DEAL_BADGE = re.compile(r'Deal · −\d+%|% Off')


def card_category(card):
    m = re.search(r'data-category="([^"]*)"', card)
    return m.group(1) if m else ''


def is_deal(card):
    if '<span class="price-was">' in card:
        return True
    m = re.search(r'<span class="discount-badge"[^>]*data-en="([^"]*)"', card)
    return bool(m and DEAL_BADGE.search(m.group(1)))


def _attr(v):
    """A value for an HTML attribute (titles carry & and ’)."""
    return v.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;')


def seo_block(title, desc, url, title_zh=''):
    return f'''  <!-- SEO:BEGIN -->
  <title data-title-en="{_attr(title)}" data-title-zh="{_attr(title_zh)}">{title}</title>
  <meta name="description" content="{desc}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{url}">
  <meta property="og:site_name" content="Seoul in Pocket">
  <meta property="og:locale" content="en_US">
  <meta property="og:locale:alternate" content="zh_CN">
  <meta property="og:image" content="{OG_IMAGE}">
  <meta property="og:image:alt" content="A Seoul street at dusk — the cover image for Seoul in Pocket">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="{OG_IMAGE}">
  <meta name="twitter:image:alt" content="A Seoul street at dusk — the cover image for Seoul in Pocket">
  <link rel="canonical" href="{url}">
  <!-- SEO:END -->'''


def hero_block(n_en, n_zh, h1_en, h1_zh, lede_en, lede_zh):
    return f'''  <section class="hero" id="top">
    <span class="hero-badge" data-en="{n_en} · Seoul" data-zh="{n_zh} · 首尔">{n_en} · Seoul</span>
    <h1 id="heroTitle" data-en-html="{h1_en[0]}" data-zh-html="{h1_zh[0]}">{h1_en[1]}</h1>
    <p id="heroDesc" data-en="{lede_en}" data-zh="{lede_zh}">{lede_en}</p>
    <div class="hero-cta">
      <a class="btn-hero btn-hero--solid" href="#list" data-en="Browse the picks" data-zh="浏览推荐">Browse the picks</a>
      <a class="btn-hero" href="/" data-en="All 101 picks" data-zh="全部 101 个">All 101 picks</a>
    </div>
  </section>'''


def set_active_chip(s, slug, chip):
    s = s.replace('<a class="chip active" href="/" data-chip="all"', '<a class="chip" href="/" data-chip="all"')
    s = s.replace('<a class="chip" href="/%s/" data-chip="%s"' % (slug, chip),
                  '<a class="chip active" href="/%s/" data-chip="%s"' % (slug, chip))
    return s


def write_page(slug, s):
    d = ROOT / slug
    d.mkdir(exist_ok=True)
    (d / 'index.html').write_text(s, encoding='utf-8')


def build_category(page):
    s = INDEX

    cards = CARD_RE.findall(s)
    if page['cat'] == 'deals':
        kept = [c for c in cards if is_deal(c)]
        dropped = [c for c in cards if not is_deal(c)]
    else:
        kept = [c for c in cards if card_category(c) == page['cat']]
        dropped = [c for c in cards if card_category(c) != page['cat']]

    n = len(kept)
    s = SEO_RE.sub(lambda m: seo_block(page['title'], page['desc'], SITE + '/' + page['slug'] + '/',
                                       page.get('title_zh', '')), s, count=1)
    s = HERO_RE.sub(lambda m: hero_block(page['n_en'], page['n_zh'], page['h1_en'], page['h1_zh'],
                                         page['lede_en'], page['lede_zh']), s, count=1)

    # list heading + count for this shelf
    s = re.sub(r'<h2 id="sectionTitle"[^>]*>[^<]*</h2>',
               '<h2 id="sectionTitle" data-en="%s" data-zh="%s">%s</h2>' % (page['list_en'], page['list_zh'], page['list_en']),
               s, count=1)
    s = s.replace('<span class="lc-count" id="sipCount">101 picks</span>',
                  '<span class="lc-count" id="sipCount">%d picks</span>' % n)

    # keep only this shelf's cards
    for c in dropped:
        assert c in s
        s = s.replace(c + '\n', '')

    s = set_active_chip(s, page['slug'], page['chip'])
    write_page(page['slug'], s)
    return n


TOOLS_RE = re.compile(r'    <section class="tools-block" id="tools".*?\n    </section>', re.S)


def build_map_page():
    s = INDEX
    tools = TOOLS_RE.findall(s)[0]
    n_cards = len(CARD_RE.findall(s))

    s = SEO_RE.sub(lambda m: seo_block(
        'The Seoul Pocket Map — free 4K map & saved Google map | Seoul in Pocket',
        'Download the illustrated Seoul Pocket Map in 4K (English or Chinese) and open the 23 saved spots in one '
        'Google map, plus the four metro hubs we walk friends through.',
        SITE + '/map/', '首尔口袋地图 — 免费 4K 地图与谷歌地图收藏 | Seoul in Pocket'), s, count=1)

    hero = '''  <section class="hero" id="top">
    <span class="hero-badge" data-en="Free · 4K · EN / 中文" data-zh="免费 · 4K · 中英">Free · 4K · EN / 中文</span>
    <h1 id="heroTitle" data-en-html="The Seoul <em>Pocket Map</em>." data-zh-html="首尔<em>口袋地图</em>。">The Seoul <em>Pocket Map</em>.</h1>
    <p id="heroDesc" data-en="One illustrated map for the whole city: download it in 4K before you fly, then open the 23 saved spots in Google Maps when you land." data-zh="一张手绘地图看遍全城：出发前下载 4K 版，落地后在谷歌地图打开 23 个收藏地点。">One illustrated map for the whole city: download it in 4K before you fly, then open the 23 saved spots in Google Maps when you land.</p>
    <div class="hero-cta">
      <a class="btn-hero btn-hero--solid" href="#tools" data-en="Download the map" data-zh="下载地图">Download the map</a>
      <a class="btn-hero" href="/" data-en="Browse %d picks" data-zh="浏览 %d 个推荐">Browse %d picks</a>
    </div>
  </section>''' % (n_cards, n_cards, n_cards)
    s = HERO_RE.sub(lambda m: hero, s, count=1)

    # strip the list chrome; the map page is the map + the four tools
    s = re.sub(r'  <!-- List head -->.*?  <!-- Search · sort · hub filter -->.*?\n  </div>\n\n', '', s, count=1, flags=re.S)
    s = re.sub(r'  <div class="load-more-wrap">.*?</div>\n\n', '', s, count=1, flags=re.S)
    s = re.sub(r'\n    <p class="empty-state".*?</p>\n', '\n', s, count=1, flags=re.S)

    # drop every card, keep the tools block
    for c in CARD_RE.findall(s):
        s = s.replace(c + '\n', '')

    # no list on this page: point the pick links at the home list
    s = s.replace('href="#list"', 'href="/"')
    s = s.replace('<a class="tools-jump" href="/" data-en="Back to picks ↑" data-zh="回到清单 ↑">Back to picks ↑</a>',
                  '<a class="tools-jump" href="/" data-en="All 101 picks ↑" data-zh="全部 101 个 ↑">All 101 picks ↑</a>')
    s = set_active_chip(s, 'map', 'map')
    write_page('map', s)


LEGAL_SHELL = '''<!DOCTYPE html>
{html_tag}
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
  <title data-title-en="{title_attr}" data-title-zh="{title_zh_attr}">{title}</title>
  <meta name="description" content="{desc}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{url}">
  <meta property="og:site_name" content="Seoul in Pocket">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="canonical" href="{url}">
  <meta name="robots" content="index, follow">
  <meta name="theme-color" content="#FAFAF8">
  <meta name="color-scheme" content="light only">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Noto+Sans+KR:wght@400;500;700&family=Noto+Serif+KR:wght@400&display=swap" rel="stylesheet">
{gtag}
  <style>
{style}
  </style>
</head>
<body>
  <div class="page">
    <header class="site-head">
      <div class="head-inner">
        <a class="logo" href="/" aria-label="Seoul in Pocket — home"><span>SEOUL</span> IN POCKET</a>
        <div class="header-actions">
          <button class="lang-badge" id="langBtn" type="button" onclick="toggleDocLang()" aria-label="Switch language"><span data-lang-toggle>EN / 中文</span></button>
        </div>
      </div>
    </header>

    <main class="prose">
{body}
    </main>

    <footer class="site-footer">
      <div class="footer-inner">
        <div>
          <div class="footer-logo">SEOUL IN POCKET</div>
          <p class="footer-desc" data-en="A working guide to Seoul from people who live here. Booking links go to Creatrip, Klook and Trip.com; we earn a small commission when you book through them, and the price you pay stays the same." data-zh="来自居住在首尔的人们的实用指南。预订链接指向 Creatrip、Klook 与 Trip.com，通过链接下单时我们会获得少量佣金，你支付的价格不变。">A working guide to Seoul from people who live here. Booking links go to Creatrip, Klook and Trip.com; we earn a small commission when you book through them, and the price you pay stays the same.</p>
          <div class="footer-links">
            <a href="/" data-en="All picks" data-zh="全部推荐">All picks</a>
            <a href="/about" data-en="About" data-zh="关于">About</a>
            <a href="/privacy" data-en="Privacy" data-zh="隐私">Privacy</a>
            <a href="/map" data-en="Map" data-zh="地图">Map</a>
            <a href="https://www.instagram.com/seoulinpocket/" target="_blank" rel="noopener" data-en="Contact · Instagram DM ↗" data-zh="联系 · Instagram 私信 ↗">Contact · Instagram DM ↗</a>
          </div>
        </div>
        <div class="footer-social-box">
          <a href="https://www.instagram.com/seoulinpocket/" target="_blank" rel="noopener" class="footer-social-link">Instagram ↗</a>
          <a href="https://www.tiktok.com/@seoulinpocket" target="_blank" rel="noopener" class="footer-social-link">TikTok ↗</a>
        </div>
        <p class="footer-copy"><span data-en="© 2026 Seoul in Pocket · Affiliate partner of Creatrip &amp; Klook" data-zh="© 2026 Seoul in Pocket · Creatrip 与 Klook 联盟伙伴">© 2026 Seoul in Pocket · Affiliate partner of Creatrip &amp; Klook</span> · <a href="https://policies.google.com/technologies/partner-sites" target="_blank" rel="noopener" data-en="Google Analytics is used on this site ↗" data-zh="本网站使用 Google Analytics ↗" style="color:inherit;text-decoration:underline;text-underline-offset:2px">Google Analytics is used on this site ↗</a></p>
      </div>
    </footer>
  </div>

  <script>
    (function () {{
      var zh = false;
      function apply() {{
        document.documentElement.setAttribute('data-lang', zh ? 'zh' : 'en');
        document.documentElement.setAttribute('lang', zh ? 'zh-Hans' : 'en');
        document.querySelectorAll('[data-zh]').forEach(function (el) {{
          el.textContent = el.getAttribute(zh ? 'data-zh' : 'data-en');
        }});
        var t = document.querySelector('title');
        if (t) {{
          var v = t.getAttribute(zh ? 'data-title-zh' : 'data-title-en');
          if (v) document.title = v;
        }}
        document.querySelectorAll('[data-aria-zh]').forEach(function (el) {{
          var v = el.getAttribute(zh ? 'data-aria-zh' : 'data-aria-en');
          if (v) el.setAttribute('aria-label', v);
        }});
        var btn = document.querySelector('[data-lang-toggle]');
        if (btn) btn.textContent = zh ? '中文 / EN' : 'EN / 中文';
      }}
      try {{ zh = localStorage.getItem('sip_lang') === 'zh'; }} catch (e) {{}}
      apply();
      window.toggleDocLang = function () {{
        zh = !zh;
        try {{ localStorage.setItem('sip_lang', zh ? 'zh' : 'en'); }} catch (e) {{}}
        apply();
      }};
    }})();
  </script>
</body>
</html>
'''


def build_legal(slug, title, desc, body, title_zh):
    s = INDEX
    style = re.search(r'  <style>\n(.*?)\n  </style>', s, re.S).group(1)
    gtag = re.search(r'  <script>\n    \(function \(\) \{\n      var q = location.search.*?  </script>', s, re.S).group(0)
    html_out = LEGAL_SHELL.format(
        html_tag=HTML_TAG, title=title, title_attr=_attr(title), title_zh_attr=_attr(title_zh),
        title_zh=title_zh, desc=desc, url=SITE + '/' + slug + '/', style=style, gtag=gtag, body=body)
    write_page(slug, html_out)


ABOUT_BODY = '''      <span class="eyebrow" data-en="About" data-zh="关于">About</span>
      <h1 data-en="Who makes this list" data-zh="这份清单是谁做的">Who makes this list</h1>
      <p class="updated" data-en="Last updated 10 December 2026" data-zh="最后更新：2026 年 12 月 10 日">Last updated 10 December 2026</p>

      <p data-en="Seoul in Pocket is written and maintained by one person who lives in Seoul and kept getting the same questions from friends flying in: which clinic, which hanok, which ticket actually works for a foreigner. This site is that answer, kept in public." data-zh="Seoul in Pocket 由一位住在首尔的人独自维护。朋友来韩国前总问同样的问题：哪家诊所、哪间韩屋、哪张门票外国人真的能用。这个网站就是那份答案，公开写下来。">Seoul in Pocket is written and maintained by one person who lives in Seoul and kept getting the same questions from friends flying in: which clinic, which hanok, which ticket actually works for a foreigner. This site is that answer, kept in public.</p>

      <h2 data-en="How the picks are chosen" data-zh="推荐是怎么选出来的">How the picks are chosen</h2>
      <ul>
        <li data-en="Every place or ticket has to be on sale right now on Creatrip, Klook or Trip.com — no closed shops, no “coming soon”." data-zh="每一个地点或门票，都必须在 Creatrip、Klook 或 Trip.com 上现在就能买到 —— 不写已关门的店，也不写“即将上线”。">Every place or ticket has to be on sale right now on Creatrip, Klook or Trip.com — no closed shops, no “coming soon”.</li>
        <li data-en="It has to work for a visitor who does not read Korean: an English or Chinese page, a foreigner-friendly desk, or a booking you can complete online." data-zh="要适合看不懂韩语的游客：有英文或中文页面、有外语服务台，或者能在网上直接完成预订。">It has to work for a visitor who does not read Korean: an English or Chinese page, a foreigner-friendly desk, or a booking you can complete online.</li>
        <li data-en="Each card links straight to the product page, so the price and the reviews you see are the partner’s live ones, not a copy we typed." data-zh="每张卡片直接链接到商品页，你看到的价格和评价都是合作方的实时数据，不是我们手打的。">Each card links straight to the product page, so the price and the reviews you see are the partner’s live ones, not a copy we typed.</li>
        <li data-en="The list holds 101 picks on purpose. A new one goes in only when it replaces something weaker." data-zh="清单故意保持在 101 个。只有当新推荐比现有某个更好时，才会替换进来。">The list holds 101 picks on purpose. A new one goes in only when it replaces something weaker.</li>
      </ul>

      <h2 data-en="How often it is updated" data-zh="多久更新一次">How often it is updated</h2>
      <p data-en="Every booking link is opened and checked each morning. When a product sells out or a page dies, it is replaced the same day; prices on the cards are refreshed when the partner changes them. Season notes (a closed observatory, a holiday schedule) are added to the card itself." data-zh="每天早上会逐个打开检查所有预订链接。商品售完或页面失效时，当天就替换；合作方改价时，卡片上的价格也会更新。季节提醒（观景台停用、假期时间）直接写在卡片上。">Every booking link is opened and checked each morning. When a product sells out or a page dies, it is replaced the same day; prices on the cards are refreshed when the partner changes them. Season notes (a closed observatory, a holiday schedule) are added to the card itself.</p>

      <h2 data-en="How the site makes money" data-zh="网站怎么赚钱">How the site makes money</h2>
      <p data-en="Seoul in Pocket is an affiliate partner of Creatrip, Klook and Trip.com. When you book through a link here, the partner pays us a small commission. The price you pay is the same as booking directly — no markup is added, and nothing in the list is paid placement." data-zh="Seoul in Pocket 是 Creatrip、Klook 与 Trip.com 的联盟伙伴。通过本站链接下单时，合作方会支付少量佣金。你支付的价格与直接预订相同 —— 不加价，清单里也没有付费排名。">Seoul in Pocket is an affiliate partner of Creatrip, Klook and Trip.com. When you book through a link here, the partner pays us a small commission. The price you pay is the same as booking directly — no markup is added, and nothing in the list is paid placement.</p>

      <h2 data-en="Corrections and questions" data-zh="更正与提问">Corrections and questions</h2>
      <p data-en="If a place closed, a price is wrong or a link is broken, tell us on Instagram (@seoulinpocket) — a direct message reaches us fastest. Businesses that want to be considered can use the “For business” button on the home page." data-zh="如果店铺关门、价格有误或链接失效，请在 Instagram（@seoulinpocket）私信告诉我们，这是最快的方式。想被收录的商家可以用首页的“商务合作”按钮。">If a place closed, a price is wrong or a link is broken, tell us on Instagram (@seoulinpocket) — a direct message reaches us fastest. Businesses that want to be considered can use the “For business” button on the home page.</p>
'''

PRIVACY_BODY = '''      <span class="eyebrow" data-en="Privacy" data-zh="隐私">Privacy</span>
      <h1 data-en="Privacy policy" data-zh="隐私政策">Privacy policy</h1>
      <p class="updated" data-en="Last updated 10 December 2026" data-zh="最后更新：2026 年 12 月 10 日">Last updated 10 December 2026</p>

      <p data-en="Seoul in Pocket is a reading site. You can browse every page without an account, and we do not ask for your name, phone number or address." data-zh="Seoul in Pocket 是一个阅读型网站。无需账号即可浏览全部内容，我们不会索取你的姓名、电话或住址。">Seoul in Pocket is a reading site. You can browse every page without an account, and we do not ask for your name, phone number or address.</p>

      <h2 data-en="What we collect" data-zh="我们收集什么">What we collect</h2>
      <ul>
        <li data-en="Analytics: Google Analytics 4 records page views, the pages you came from, your approximate location (city level), device type and clicks on booking links. We use it to see which picks people actually want." data-zh="统计：Google Analytics 4 会记录浏览页数、来源页面、大致位置（城市级）、设备类型，以及预订链接的点击。我们用它判断哪些推荐真的有人想看。">Analytics: Google Analytics 4 records page views, the pages you came from, your approximate location (city level), device type and clicks on booking links. We use it to see which picks people actually want.</li>
        <li data-en="Newsletter (“Seoul Picks”): the email box asks for an address. It is not yet connected to a mailing service, so nothing you type is stored or sent. When the letter goes live this page will name the provider and every letter will carry a one-click unsubscribe." data-zh="邮件订阅（“Seoul Picks”）：订阅框会请你填写邮箱。目前尚未接入邮件服务，你填写的内容不会被保存或发送。正式上线时本页会写明服务商，每封信也会带一键退订。">Newsletter (“Seoul Picks”): the email box asks for an address. It is not yet connected to a mailing service, so nothing you type is stored or sent. When the letter goes live this page will name the provider and every letter will carry a one-click unsubscribe.</li>
        <li data-en="Business enquiries: the “For business” form asks for a business name and a contact. It is shown on screen only and is not submitted to a server." data-zh="商务咨询：“商务合作”表单会问商家名称与联系方式。它只在屏幕上显示，不会提交到服务器。">Business enquiries: the “For business” form asks for a business name and a contact. It is shown on screen only and is not submitted to a server.</li>
        <li data-en="Local storage: your language choice and an analytics opt-out flag are kept in your browser. They never leave your device." data-zh="本地存储：语言选择与统计退出标记保存在你的浏览器里，不会被上传。">Local storage: your language choice and an analytics opt-out flag are kept in your browser. They never leave your device.</li>
      </ul>

      <h2 data-en="Cookies and partner tracking" data-zh="Cookie 与合作方追踪">Cookies and partner tracking</h2>
      <p data-en="When you click a booking link, Creatrip, Klook or Trip.com may set their own cookies so the booking is credited to this site (Creatrip’s window is 30 days). Those cookies are set by the partner, not by us, and their own privacy policies apply once you are on their site." data-zh="点击预订链接后，Creatrip、Klook 或 Trip.com 可能设置它们自己的 Cookie，用于把订单归因到本站（Creatrip 为 30 天）。这些 Cookie 由合作方设置，进入对方网站后适用其隐私政策。">When you click a booking link, Creatrip, Klook or Trip.com may set their own cookies so the booking is credited to this site (Creatrip’s window is 30 days). Those cookies are set by the partner, not by us, and their own privacy policies apply once you are on their site.</p>
      <p data-en="You can turn our analytics off completely: open seoulinpocket.com/?gaoff=1 once and this browser stops sending anything to Google Analytics. /?gaon=1 turns it back on." data-zh="你可以彻底关闭本站的统计：打开一次 seoulinpocket.com/?gaoff=1，这个浏览器就不再向 Google Analytics 发送任何数据；/?gaon=1 可恢复。">You can turn our analytics off completely: open seoulinpocket.com/?gaoff=1 once and this browser stops sending anything to Google Analytics. /?gaon=1 turns it back on.</p>

      <h2 data-en="Your choices" data-zh="你的选择">Your choices</h2>
      <p data-en="You can ask what we hold about you, or ask us to delete it, by sending a direct message to @seoulinpocket on Instagram. Because we do not run accounts, in most cases there is nothing stored to delete beyond the analytics described above." data-zh="你可以通过 Instagram 私信 @seoulinpocket，询问我们持有你的哪些信息，或要求删除。由于本站没有账号系统，除了上面提到的统计之外，通常没有保存任何内容。">You can ask what we hold about you, or ask us to delete it, by sending a direct message to @seoulinpocket on Instagram. Because we do not run accounts, in most cases there is nothing stored to delete beyond the analytics described above.</p>

      <h2 data-en="Children" data-zh="未成年人">Children</h2>
      <p data-en="The site is written for adult travellers and is not directed at children under 14." data-zh="本站面向成年旅客，不面向 14 岁以下儿童。">The site is written for adult travellers and is not directed at children under 14.</p>
'''


def build_sitemap():
    urls = [('/', '1.0', 'weekly')] + [
        ('/beauty/', '0.8', 'weekly'), ('/kpop/', '0.8', 'weekly'), ('/food/', '0.8', 'weekly'),
        ('/stays/', '0.8', 'weekly'), ('/tickets/', '0.8', 'weekly'), ('/deals/', '0.7', 'daily'),
        ('/map/', '0.7', 'monthly'), ('/about/', '0.4', 'yearly'), ('/privacy/', '0.3', 'yearly'),
        ('/guides/', '0.7', 'monthly'),
        ('/guides/tax-refund/', '0.6', 'monthly'), ('/guides/airport-exchange/', '0.6', 'monthly'),
        ('/guides/palace-hours/', '0.6', 'monthly'), ('/guides/last-train/', '0.6', 'monthly'),
        ('/itinerary/3-days/', '0.7', 'weekly'),
    ]
    body = '\n'.join(
        '  <url>\n    <loc>%s%s</loc>\n    <lastmod>2026-12-10</lastmod>\n    <changefreq>%s</changefreq>\n    <priority>%s</priority>\n  </url>'
        % (SITE, path, freq, prio) for path, prio, freq in urls)
    (ROOT / 'sitemap.xml').write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + body + '\n</urlset>\n', encoding='utf-8')


# ══════════════════════════════════════════════════════════════════════════
# P2 — guides and the three-day itinerary
#
# Same rule as the category pages: index.html is the source. Every card on a
# guide is lifted from index.html by product name, so the daily 07:30 link check
# that rebuilds these pages also keeps the guide cards live and current.
# ══════════════════════════════════════════════════════════════════════════
import json
import html as _html

import p2_content

STYLE_BLOCK = re.search(r'  <style>\n(.*?)\n  </style>', INDEX, re.S).group(1)
GTAG_BLOCK = re.search(r'  <script>\n    \(function \(\) \{\n      var q = location.search.*?  </script>', INDEX, re.S).group(0)
CHIPS_BLOCK = re.search(r'  <div class="chips-rail">.*?\n  </div>', INDEX, re.S).group(0)
FOOTER_BLOCK = re.search(r'  <footer class="site-footer">.*?</footer>', INDEX, re.S).group(0)
# The shared footer's "Seoul Picks" button opens a modal that only exists on the home page.
FOOTER_BLOCK = re.sub(r'\n\s*<button type="button" class="footer-social-link" onclick="openVipModal\(\)".*?</button>', '', FOOTER_BLOCK, flags=re.S)

_map_start = INDEX.index('      <div class="tool-mapcard" id="mapModule">')
_map_end = INDEX.index('<details class="tool-acc" id="accCheckout">')
MAP_CARD = INDEX[_map_start:_map_end].rstrip()
# The toast handler the downloads call is defined on the home page only; the guide pages
# leave it off and let /sip-track.js send map_download from the click itself.
MAP_CARD = re.sub(r"\s+onclick=\"handleMapDownload\('[a-z]+'\)\"", '', MAP_CARD)

CARD_BY_TITLE = {}
for _c in CARD_RE.findall(INDEX):
    _m = re.search(r'data-title="([^"]*)"', _c)
    if _m:
        CARD_BY_TITLE[_html.unescape(_m.group(1))] = _c.replace('spot-card spot-card--lead', 'spot-card')

MISSING_CARDS = []


# ── One idea per line ──────────────────────────────────────────────────────
# Mobile reads best when a paragraph is set as short blocks instead of one wall of
# text. Every prose string is cut at a sentence end (. ! ? for English, 。！？ for
# Chinese) and, for meta / opening-hour strings, at the '·' separator. Each unit
# becomes <span class="sent">, which GUIDE_CSS stacks as a block with a few pixels
# of air — the line break plus a small gap between ideas.
#
# An explicit \n left in the copy is not a break any more. It used to become a
# forced <br> on the phone, which cut a sentence that fits its line into two stubs
# and made the pages long to scroll. A \n that falls mid-sentence now closes up with
# a space inside the same block and the phone wraps the sentence by itself; only a
# sentence end (or a '·' between facts) starts a new block.
SENT_ZH = re.compile(r'(?<=[。！？])(?!</)')
SENT_EN = re.compile(r'(?<=[.!?])\s+(?=<(?!/)|[A-Z0-9\u201c\u2018"₩])', re.U)
# A semicolon between two full clauses is a break too; a list's "x; y" stays.
SEMI_EN = re.compile(r'(?<=;)\s+(?=[A-Z])')
# A sentence that ends inside a <strong>/<em> closes its tag first; break after it too.
TAG_END = re.compile(r'(?<=</strong>)\s+(?=<(?!/)|[A-Z0-9\u201c\u2018"₩])')
DOT = re.compile(r'\s*·\s*')
MARK = '\x00'
# Entities hold characters the split rules look for ('&amp; Tours' is not a semicolon
# clause), so they are parked on private-use markers while a string is cut.
ENTITIES = (('&amp;', '\x01'), ('&#39;', '\x02'), ('&quot;', '\x03'), ('&nbsp;', '\x04'))


# A cut that lands mid-sentence is closed up rather than broken: a space between
# words, nothing between two CJK glyphs (a space there reads as a gap).
CJK_END = re.compile(r'[\u3000-\u303f\u3400-\u9fff\uff00-\uffef]$')


def _join(prev, nxt):
    return prev + nxt if CJK_END.search(prev) else prev + ' ' + nxt


def _units(s, dots=False):
    """Prose string -> [text], one entry per block. A \n that falls mid-sentence is
    joined into its block instead of starting a new one."""
    out = []
    for k, v in ENTITIES:
        s = s.replace(k, v)
    for c_i, chunk in enumerate(s.split('\n')):
        chunk = chunk.strip()
        if not chunk:
            continue
        if dots:
            for i, p in enumerate(x.strip() for x in DOT.split(chunk)):
                if not p:
                    continue
                soft = False
                if i == 0 and c_i > 0 and out:
                    soft = not re.search(r'[.!?。！？]$', out[-1][0])
                out.append((p, soft))
            continue
        parts = SENT_ZH.sub(MARK, chunk)
        parts = SENT_EN.sub(MARK, parts)
        parts = SEMI_EN.sub(MARK, parts)
        parts = TAG_END.sub(MARK, parts)
        first = True
        for p in parts.split(MARK):
            p = p.strip()
            if not p:
                continue
            soft = False
            if first and c_i > 0 and out:
                soft = not re.search(r'[.!?。！？]$', out[-1][0])
            out.append((p, soft))
            first = False
    for k, v in ENTITIES:
        out = [(u.replace(v, k), soft) for u, soft in out]
    merged = []
    for text, soft in out:
        if soft and merged:
            merged[-1] = _join(merged[-1], text)
            continue
        merged.append(text)
    return merged


def _prose(s, dots=False):
    units = _units(s, dots)
    if not units:
        return s
    if len(units) < 2 and '\n' not in s:
        return s
    return ''.join('<span class="sent">' + u + '</span>' for u in units)


def _prose_html(s):
    """Same treatment inside list markup — one <li> at a time, so no span ever
    opens before a tag and closes after it."""
    return re.sub(r'<li>(.*?)</li>', lambda m: '<li>%s</li>' % _prose(m.group(1)), s, flags=re.S)


def _lang(en, zh, prose=False, dots=False):
    if prose or dots:
        en, zh = _prose(en, dots), _prose(zh, dots)
    return ('<span class="lang-en">%s</span><span class="lang-zh">%s</span>' % (en, zh))


def _cards_block(items, head_en, head_zh, anchor=''):
    cards = []
    for title in items:
        card = CARD_BY_TITLE.get(title)
        if card is None:
            MISSING_CARDS.append(title)
            continue
        cards.append(card)
    if not cards:
        return ''
    return ('  <div class="g-picks"%s>\n'
            '    <div class="g-picks-head"><h3>%s</h3><span>Creatrip · Klook · Trip.com</span></div>\n'
            '    <div class="cards-container">\n%s\n    </div>\n'
            '  </div>\n') % (
        (' id="%s"' % anchor) if anchor else '',
        _lang(head_en, head_zh),
        '\n\n'.join(cards))


def _guide_blocks(blocks):
    out = []
    picks_seen = False
    for b in blocks:
        t = b['t']
        if t == 'h2':
            out.append('  <h2>%s</h2>' % _lang(b['en'], b['zh']))
        elif t == 'p':
            out.append('  <p>%s</p>' % _lang(b['en'], b['zh'], prose=True))
        elif t == 'html':
            out.append('  <div class="lang-en">%s</div>\n  <div class="lang-zh">%s</div>'
                       % (_prose_html(b['en']), _prose_html(b['zh'])))
        elif t == 'callout':
            out.append('  <div class="g-callout"><p>%s</p></div>' % _lang(b['en'], b['zh'], prose=True))
        elif t == 'facts':
            rows = []
            for label_en, label_zh, val_en, val_zh in b['rows']:
                rows.append('    <div class="g-fact"><dt>%s</dt><dd>%s</dd></div>'
                            % (_lang(label_en, label_zh), _lang(val_en, val_zh, prose=True, dots=True)))
            out.append('  <dl class="g-facts">\n%s\n  </dl>' % '\n'.join(rows))
        elif t == 'steps':
            lis = ['    <li>%s</li>' % _lang(en, zh, prose=True) for en, zh in zip(b['en'], b['zh'])]
            out.append('  <ol class="g-steps">\n%s\n  </ol>' % '\n'.join(lis))
        elif t == 'picks':
            anchor = '' if picks_seen else 'picks'
            picks_seen = True
            out.append(_cards_block(b['items'], b['en'], b['zh'], anchor))
        else:
            raise SystemExit('unknown block type: %r' % t)
    return '\n\n'.join(x for x in out if x)


GUIDE_CSS = '''
    /* ── P2: guides & itinerary ─────────────────────────────────────────────
       Language: prose ships in both languages; CSS shows one, the toggle only
       flips <html data-lang>. Cards keep the site's data-en/data-zh + JS swap. */
    html[data-lang="en"] .lang-zh { display: none !important; }
    html[data-lang="zh"] .lang-en { display: none !important; }

    .head-note {
      font-size: .55rem; font-weight: 700; letter-spacing: .16em; text-transform: uppercase;
      color: var(--faint); white-space: nowrap;
    }
    @media (max-width: 420px) { .head-note { display: none; } }

    .g-wrap { max-width: 760px; margin: 0 auto; padding: 4px var(--pad) 34px; }
    .g-meta {
      font-size: .6rem; line-height: 1.62; letter-spacing: .09em; text-transform: uppercase;
      color: var(--faint); border-bottom: 1px solid var(--line); padding-bottom: 14px; margin-bottom: 24px;
    }
    .g-meta .sent { display: block; }
    .g-meta .sent + .sent { margin-top: 4px; }
    .g-wrap h2 {
      font-family: var(--font-serif); font-weight: 400; font-size: 1.52rem; line-height: 1.2;
      letter-spacing: -.01em; margin: 32px 0 12px;
    }
    .g-wrap h3 { font-family: var(--font-serif); font-weight: 400; font-size: 1.12rem; margin: 0; }
    .g-wrap p, .g-wrap li { font-size: .9rem; line-height: 1.62; color: var(--ink-soft); }
    .g-wrap p { margin-bottom: 14px; }
    .g-wrap ul, .g-wrap ol { margin: 0 0 18px; padding-left: 20px; }
    .g-wrap li { margin-bottom: 8px; }
    /* One idea per line: each .sent is its own block, with a few px between ideas. */
    .sent { display: block; }
    .sent + .sent { margin-top: 5px; }
    .g-wrap p .sent + .sent, .g-wrap li .sent + .sent { margin-top: 5px; }
    .g-wrap strong { color: var(--ink); font-weight: 600; }
    .g-wrap a { color: var(--accent); text-underline-offset: 2px; }
    .g-wrap .eyebrow { display: block; margin-bottom: 6px; }

    /* The hero lede on guide pages is set the same way, with a little more air
       between the units than the body copy. */
    body.guide .hero p { line-height: 1.62; }
    body.guide .hero p .sent + .sent { margin-top: 5px; }
    body.guide .hero-cta { margin-top: 18px; }

    .g-callout {
      border-left: 2px solid var(--accent); background: var(--accent-soft);
      padding: 13px 15px; margin: 18px 0 22px;
    }
    .g-callout p { font-size: .84rem; line-height: 1.62; margin: 0; color: var(--ink); }
    .g-callout p .sent + .sent { margin-top: 5px; }

    .g-facts { border-top: 1px solid var(--ink); margin: 6px 0 22px; }
    .g-fact { display: block; padding: 11px 0; border-bottom: 1px solid var(--line); }
    .g-fact dt {
      font-size: .62rem; font-weight: 700; letter-spacing: .1em; text-transform: uppercase;
      color: var(--muted); margin-bottom: 3px;
    }
    .g-fact dd { font-size: .84rem; line-height: 1.62; color: var(--ink); }
    .g-fact dd .sent + .sent { margin-top: 3px; }
    @media (min-width: 620px) {
      .g-fact { display: flex; gap: 16px; align-items: baseline; }
      .g-fact dt { flex: 0 0 34%; margin-bottom: 0; }
      .g-fact dd { flex: 1 1 auto; }
    }

    .g-steps { counter-reset: gstep; list-style: none; padding-left: 0; }
    .g-steps li { counter-increment: gstep; position: relative; padding-left: 30px; margin-bottom: 12px; }
    .g-steps li::before {
      content: counter(gstep); position: absolute; left: 0; top: 2px;
      width: 20px; height: 20px; border: 1px solid var(--accent); border-radius: 50%;
      color: var(--accent); font-size: .58rem; font-weight: 700;
      display: flex; align-items: center; justify-content: center;
    }

    .g-picks { margin: 24px 0 26px; }
    .g-picks-head {
      display: flex; align-items: baseline; justify-content: space-between; gap: 12px;
      border-top: 1px solid var(--ink); padding-top: 10px; margin-bottom: 12px;
    }
    .g-picks-head span {
      font-size: .54rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase;
      color: var(--faint); white-space: nowrap;
    }
    .g-picks .cards-container { padding: 0; max-width: none; gap: 22px; }
    @media (min-width: 620px) { .g-picks .cards-container { grid-template-columns: 1fr 1fr; gap: 24px 20px; } }
    .g-picks .spot-title { font-size: 1.05rem; }

    .g-end { border-top: 1px solid var(--ink); margin-top: 8px; background: var(--surface); }
    .g-related h2 { margin-top: 4px; }
    .g-catlinks { display: flex; flex-wrap: wrap; gap: 8px; margin: 4px 0 26px; }
    .g-catlink {
      display: inline-flex; align-items: center; gap: 5px; text-decoration: none;
      border: 1px solid var(--line); border-radius: 3px; padding: 8px 11px;
      font-size: .64rem; font-weight: 700; letter-spacing: .06em; text-transform: uppercase;
      color: var(--ink); background: var(--bg);
    }
    .g-catlink:hover { border-color: var(--accent); color: var(--accent); }
    .g-end .tool-mapcard { margin-top: 6px; }
    /* No bottom bar on guide pages, so drop the space reserved for it. */
    .site-footer { padding-bottom: 34px; }
    @media (min-width: 768px) { .site-footer { padding-bottom: 42px; } }
    .g-credit { font-size: .62rem; line-height: 1.6; color: var(--faint); margin-top: 18px; }

    /* guides index */
    .g-list { border-top: 1px solid var(--ink); }
    .g-row {
      display: flex; gap: 14px; align-items: flex-start;
      padding: 18px 0; border-bottom: 1px solid var(--line);
      text-decoration: none; color: inherit;
    }
    .g-row:hover .g-row-title { color: var(--accent); }
    .g-row-num {
      flex: 0 0 26px; font-size: .6rem; font-weight: 700; letter-spacing: .12em;
      color: var(--accent); padding-top: 5px;
    }
    .g-row-body { flex: 1 1 auto; display: block; }
    .g-row-title {
      display: block; font-family: var(--font-serif); font-size: 1.24rem; line-height: 1.22;
      color: var(--ink); transition: color .18s ease;
    }
    .g-row-sub { display: block; font-size: .74rem; line-height: 1.62; color: var(--muted); margin-top: 6px; }
    .g-row-arrow { flex: 0 0 auto; color: var(--faint); font-size: .9rem; padding-top: 4px; }

    /* itinerary */
    .g-day { padding-top: 6px; }
    .g-day + .g-day { border-top: 1px solid var(--ink); margin-top: 34px; padding-top: 24px; }
    .g-day-label {
      display: inline-block; font-size: .58rem; font-weight: 700; letter-spacing: .16em;
      text-transform: uppercase; color: var(--accent); margin-bottom: 5px;
    }
    .g-day h2 { margin: 2px 0 8px; }
    .g-day-sub {
      font-size: .7rem; line-height: 1.62; letter-spacing: .04em; color: var(--muted); margin-bottom: 14px;
    }
    .g-day-sub .sent + .sent { margin-top: 2px; }
    .g-tl { list-style: none; padding-left: 0; margin: 4px 0 0; border-top: 1px solid var(--line); }
    .g-tl li { display: flex; gap: 13px; padding: 14px 0; border-bottom: 1px solid var(--line-soft); margin: 0; }
    .g-tl-time {
      flex: 0 0 46px; font-size: .68rem; font-weight: 700; letter-spacing: .02em;
      color: var(--accent); padding-top: 2px;
    }
    .g-tl-body { flex: 1 1 auto; }
    .g-tl-body strong {
      display: block; font-size: .86rem; font-weight: 600; line-height: 1.32; color: var(--ink); margin-bottom: 5px;
    }
    .g-tl-body p { font-size: .78rem; line-height: 1.62; color: var(--muted); margin: 0; }
    .g-tl-body p .sent + .sent { margin-top: 4px; }
    .g-jump { display: flex; flex-wrap: wrap; gap: 7px; margin: 0 0 10px; }

    /* ── Phones: a hair more room per line ──────────────────────────────────
       Prose is set one idea per line, so a sentence that misses the measure by a
       word or two drops that word onto a line of its own. On phones the body copy
       goes down by 0.4px and the tracking tightens by a hundredth of an em, which
       is invisible at reading size but buys about 5% more characters per line.
       Cards keep their own sizes; only the running text moves. */
    @media (max-width: 640px) {
      .g-wrap p, .g-wrap li, .g-wrap .g-callout p, .g-wrap .g-fact dd, .g-wrap .g-tl-body p,
      .g-wrap .g-day-sub, .g-wrap .g-row-sub, .g-wrap .g-credit,
      body.guide .hero p {
        letter-spacing: -.006em;
      }
      .g-wrap p, .g-wrap li, body.guide .hero p { font-size: .875rem; }
      .g-wrap .g-callout p, .g-wrap .g-fact dd { font-size: .82rem; }
      .g-wrap .g-tl-body p { font-size: .765rem; }
      .g-wrap .g-row-sub { font-size: .725rem; }
      /* A heading that needs two lines splits them evenly instead of hanging one
         word. Supported in current Safari, Chrome and Firefox; older browsers get
         the plain wrap they had before. */
      .g-wrap h2 { text-wrap: balance; }
      .g-picks .spot-title { text-wrap: balance; }
      /* Prose gets the same treatment: a sentence block whose last line held one or
         two words now evens its lines out. Same line count and same height as a
         plain wrap — the words just sit closer to the measure — so this replaces the
         forced break we used to put in the copy, without lengthening the page.
         Blocks longer than the browser's balance limit (about 6 lines) keep the
         plain wrap, and browsers without 'balance' ignore the line. */
      .g-wrap .sent, body.guide .hero p .sent, .g-wrap p, .g-wrap li, .g-wrap .g-fact dd,
      .g-wrap .g-callout p, .g-wrap .g-tl-body p, .g-wrap .g-day-sub, body.guide .hero p {
        text-wrap: balance;
      }
      /* The card description under a pick is running text too, but only inside
         the guide pages — index.html keeps its own size. */
      .g-picks .spot-desc { font-size: .785rem; letter-spacing: -.006em; }
    }

    /* Holiday skin on a guide: the chips bar here has no stats strip above it,
       so the seasonal santa and reindeer get a rule of their own to sit on. The
       36px gap is the pair's height (34px) plus the two pixels that cross the
       rule, so the antlers and the pom stay clear of the header above. */
    html[data-season="holiday"] body.guide .chips-rail {
      margin-top: 36px;
      border-top: 1px solid var(--line);
    }
    /* No pair under 360px, so the rail keeps its old 12px of air. */
    @media (max-width: 359px) {
      html[data-season="holiday"] body.guide .chips-rail { margin-top: 12px; }
    }
'''

GUIDE_SHELL = '''<!DOCTYPE html>
{{HTML_TAG}}
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
{{SEO}}
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="theme-color" content="#FAFAF8">
  <meta name="color-scheme" content="light only">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Noto+Sans+KR:wght@400;500;700&family=Noto+Serif+KR:wght@400&display=swap" rel="stylesheet">
{{GTAG}}
  <script src="/sip-track.js?v=20261210" defer></script>
  <style>
{{STYLE}}
{{GUIDE_CSS}}
  </style>
{{JSONLD}}
</head>
<body class="guide">

  <div class="page">
  <header class="site-head">
    <div class="head-inner">
      <a class="logo" href="/" aria-label="Seoul in Pocket — home">
        <span>SEOUL</span> IN POCKET
      </a>
      <div class="header-actions">
        <span class="head-note">{{HEADNOTE}}</span>
        <button class="lang-badge" id="langBtn" type="button" onclick="toggleGuideLang()" aria-label="Switch language">
          <span class="lang-label" data-lang-label="en">EN / 中文</span><span class="lang-label" data-lang-label="zh">中文 / EN</span>
        </button>
      </div>
    </div>
  </header>

{{CHIPS}}

  <section class="hero" id="top">
    <span class="hero-badge">{{BADGE}}</span>
    <h1>{{H1}}</h1>
    <p>{{LEDE}}</p>
    <div class="hero-cta">{{CTA}}</div>
  </section>

{{MAIN}}

{{FOOTER}}
  </div>

  <script>
    (function () {
      var zh = false;
      try { zh = localStorage.getItem('sip_lang') === 'zh'; } catch (e) {}
      function apply() {
        document.documentElement.setAttribute('data-lang', zh ? 'zh' : 'en');
        document.documentElement.setAttribute('lang', zh ? 'zh-Hans' : 'en');
        document.querySelectorAll('[data-zh]').forEach(function (el) {
          var v = el.getAttribute(zh ? 'data-zh' : 'data-en');
          if (v !== null) el.textContent = v;
        });
        var t = document.querySelector('title');
        if (t) {
          var v = t.getAttribute(zh ? 'data-title-zh' : 'data-title-en');
          if (v) document.title = v;
        }
        document.querySelectorAll('[data-aria-zh]').forEach(function (el) {
          var v = el.getAttribute(zh ? 'data-aria-zh' : 'data-aria-en');
          if (v) el.setAttribute('aria-label', v);
        });
      }
      window.toggleGuideLang = function () {
        zh = !zh;
        try { localStorage.setItem('sip_lang', zh ? 'zh' : 'en'); } catch (e) {}
        apply();
      };
      apply();
    })();
  </script>
</body>
</html>
'''


def _fill(tpl, **kw):
    out = tpl
    for k, v in kw.items():
        out = out.replace('{{%s}}' % k, v)
    return out


def _chips(active_href):
    s = CHIPS_BLOCK.replace('<a class="chip active" href="/" data-chip="all"', '<a class="chip" href="/" data-chip="all"')
    s = s.replace('<a class="chip" href="%s"' % active_href, '<a class="chip active" href="%s"' % active_href)
    return s


def _jsonld(headline, desc, url):
    data = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": headline,
        "description": desc,
        "url": url,
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "publisher": {"@type": "Organization", "name": "Seoul in Pocket", "url": SITE + "/"},
        "dateModified": "2026-12-10",
        "inLanguage": "en",
    }
    return '  <script type="application/ld+json">\n  %s\n  </script>' % json.dumps(data, ensure_ascii=False)


def _page(seo, headnote, badge, h1, lede, cta, main, chips_active, jsonld):
    return _fill(
        GUIDE_SHELL,
        HTML_TAG=HTML_TAG, SEO=seo, GTAG=GTAG_BLOCK, STYLE=STYLE_BLOCK, GUIDE_CSS=GUIDE_CSS, JSONLD=jsonld,
        HEADNOTE=headnote, CHIPS=_chips(chips_active), BADGE=badge, H1=h1, LEDE=lede, CTA=cta,
        MAIN=main, FOOTER=FOOTER_BLOCK)


def _guide_main(g):
    url = SITE + '/guides/' + g['slug'] + '/'
    body = _guide_blocks(g['blocks'])
    related = ''.join(
        '      <a class="g-catlink" href="%s">%s <span aria-hidden="true">→</span></a>\n'
        % (href, _lang(en, zh)) for href, en, zh in g['related'])
    main = (
        '  <article class="g-wrap">\n'
        '  <p class="g-meta">%s</p>\n\n%s\n'
        '  </article>\n\n'
        '  <section class="g-end" id="map">\n'
        '    <div class="g-wrap">\n'
        '      <div class="g-related">\n'
        '        <span class="eyebrow">%s</span>\n'
        '        <h2>%s</h2>\n'
        '        <div class="g-catlinks">\n%s        </div>\n'
        '      </div>\n'
        '%s\n'
        '      <p class="g-credit">%s</p>\n'
        '    </div>\n'
        '  </section>\n'
    ) % (
        _lang(g['meta_en'], g['meta_zh'], dots=True), body,
        _lang('Keep going', '继续看'),
        _lang('Other pages for this trip', '这趟旅程的其他页面'),
        related, MAP_CARD,
        _lang('Prices on the cards are the partner’s live prices on the day you open them; '
              'booking links may earn us a commission at no extra cost to you.',
              '卡片上的价格是你打开当天的合作方实时价格；通过预订链接下单我们可能获得少量佣金，你支付的价格不变。'))
    seo = seo_block(g['title'], g['desc'], url, g['title_zh'])
    badge = _lang(g['badge_en'], g['badge_zh'])
    h1 = _lang(g['h1_en'], g['h1_zh'])
    lede = _lang(g['lede_en'], g['lede_zh'], prose=True)
    cta = ('<a class="btn-hero btn-hero--solid" href="#picks">%s</a>\n'
           '      <a class="btn-hero" href="#map">%s</a>'
           % (_lang('The picks', '相关推荐'), _lang('Free 4K map', '免费 4K 地图')))
    page = _page(seo, 'Guide %s · Winter 2026' % g['num'], badge, h1, lede, cta, main,
                 '/guides/%s/' % g['slug'], _jsonld(g['title'], g['desc'], url))
    d = ROOT / 'guides' / g['slug']
    d.mkdir(parents=True, exist_ok=True)
    (d / 'index.html').write_text(page, encoding='utf-8')


def build_guides():
    (ROOT / 'guides').mkdir(exist_ok=True)
    for g in p2_content.GUIDES:
        _guide_main(g)
        print('guides/%s built' % g['slug'])

    it = p2_content.ITINERARY
    url = SITE + '/itinerary/3-days/'
    days = []
    jump = []
    for i, day in enumerate(it['days'], 1):
        jump.append('      <a class="g-catlink" href="#day-%d">%s</a>' % (i, _lang(day['label_en'], day['label_zh'])))
        stops = '\n'.join(
            '        <li><span class="g-tl-time">%s</span><div class="g-tl-body"><strong>%s</strong>'
            '<p>%s</p></div></li>' % (time, _lang(t_en, t_zh), _lang(d_en, d_zh, prose=True))
            for time, t_en, d_en, t_zh, d_zh in day['stops'])
        days.append(
            '  <section class="g-day" id="day-%d">\n'
            '    <span class="g-day-label">%s</span>\n'
            '    <h2>%s</h2>\n'
            '    <p class="g-day-sub">%s</p>\n'
            '    <div class="g-callout"><p>%s</p></div>\n'
            '    <ol class="g-tl">\n%s\n    </ol>\n%s'
            '  </section>\n' % (
                i, _lang(day['label_en'], day['label_zh']),
                _lang(day['title_en'], day['title_zh']),
                _lang(day['sub_en'], day['sub_zh'], prose=True, dots=True),
                _lang(day['note_en'], day['note_zh'], prose=True),
                stops,
                _cards_block(day['items'], day['picks_en'], day['picks_zh'])))

    stay = _cards_block(it['stay_items'], it['stay_en'], it['stay_zh'])
    main = (
        '  <article class="g-wrap">\n'
        '  <p class="g-meta">%s</p>\n'
        '  <p>%s</p>\n'
        '  <div class="g-jump">\n%s\n      <a class="g-catlink" href="#sleep">%s</a>\n  </div>\n\n'
        '%s\n\n'
        '  </article>\n\n'
        '  <section class="g-end">\n'
        '    <div class="g-wrap">\n'
        '      <div class="g-related">\n'
        '        <span class="eyebrow">%s</span>\n'
        '        <h2 id="sleep">%s</h2>\n'
        '        <p>%s</p>\n'
        '        <div class="g-catlinks">%s</div>\n'
        '      </div>\n'
        '%s\n'
        '      <p class="g-credit">%s</p>\n'
        '    </div>\n'
        '  </section>\n'
    ) % (
        _lang(it['meta_en'], it['meta_zh'], dots=True),
        _lang('Run it as written if your first full day\n'
              'is Wednesday to Sunday.\n'
              'On a Monday, start with Day 2.\n'
              'On a Tuesday, Day 1 loses Gyeongbokgung\n'
              'but keeps Changdeokgung.',
              '如果第一天完整日是周三到周日，就照这个顺序走。\n'
              '第一天是周一，先从第 2 天开始。\n'
              '如果是周二，第 1 天去掉景福宫、改去昌德宫。',
              prose=True),
        '\n'.join(jump), _lang('Where to sleep', '住哪里'),
        '\n'.join(days),
        _lang('Keep going', '继续看'),
        _lang(it['stay_en'], it['stay_zh']),
        _lang(it['stay_note_en'], it['stay_note_zh'], prose=True),
        ''.join('      <a class="g-catlink" href="%s">%s <span aria-hidden="true">→</span></a>\n'
                % (href, _lang(en, zh)) for href, en, zh in it['related']),
        stay,
        _lang('Let’s see what you find—send us the good ones\n'
              'on Instagram @seoulinpocket.',
              '发现了好地方，\n就在 Instagram @seoulinpocket 告诉我们。', prose=True))
    seo = seo_block(it['title'], it['desc'], url, it['title_zh'])
    cta = ('<a class="btn-hero btn-hero--solid" href="#day-1">%s</a>\n'
           '      <a class="btn-hero" href="#sleep">%s</a>'
           % (_lang('Start with Day 1', '从第 1 天开始'), _lang('Where to sleep', '住哪里')))
    page = _page(seo, 'Itinerary · 3 days', _lang(it['badge_en'], it['badge_zh']),
                 _lang(it['h1_en'], it['h1_zh']), _lang(it['lede_en'], it['lede_zh'], prose=True), cta, main,
                 '/itinerary/3-days/', _jsonld(it['title'], it['desc'], url))
    d = ROOT / 'itinerary' / '3-days'
    d.mkdir(parents=True, exist_ok=True)
    (d / 'index.html').write_text(page, encoding='utf-8')
    print('itinerary/3-days built')


def build_guides_index():
    url = SITE + '/guides/'
    rows = []
    for g in p2_content.GUIDES:
        rows.append(
            '  <a class="g-row" href="/guides/%s/">\n'
            '    <span class="g-row-num">%s</span>\n'
            '    <span class="g-row-body"><span class="g-row-title">%s</span>'
            '<span class="g-row-sub">%s</span></span>\n'
            '    <span class="g-row-arrow" aria-hidden="true">→</span>\n'
            '  </a>' % (g['slug'], g['num'], _lang(g['nav_en'], g['nav_zh']),
                        _lang(g['blurb_en'], g['blurb_zh'], prose=True)))
    it = p2_content.ITINERARY
    rows.append(
        '  <a class="g-row" href="/itinerary/3-days/">\n'
        '    <span class="g-row-num">05</span>\n'
        '    <span class="g-row-body"><span class="g-row-title">%s</span>'
        '<span class="g-row-sub">%s</span></span>\n'
        '    <span class="g-row-arrow" aria-hidden="true">→</span>\n'
        '  </a>' % (_lang('The 3-day plan', '三日路线'), _lang(it['blurb_en'], it['blurb_zh'], prose=True)))

    title = 'Seoul guides — tax refund, airport money, palaces, last trains | Seoul in Pocket'
    desc = ('Four long answers for a Seoul trip: the tax refund limits, money and transit cards at Incheon '
            'Airport, which palace closes on which day, and how to get home after the last train.')
    main = (
        '  <article class="g-wrap">\n'
        '  <p class="g-meta">%s</p>\n'
        '  <p>%s</p>\n'
        '  <div class="g-list">\n%s\n  </div>\n'
        '  </article>\n\n'
        '  <section class="g-end" id="map">\n'
        '    <div class="g-wrap">\n'
        '      <div class="g-related">\n'
        '        <span class="eyebrow">%s</span>\n'
        '        <h2>%s</h2>\n'
        '        <div class="g-catlinks">\n'
        '          <a class="g-catlink" href="/map/">%s <span aria-hidden="true">→</span></a>\n'
        '          <a class="g-catlink" href="/tickets/">%s <span aria-hidden="true">→</span></a>\n'
        '        </div>\n'
        '      </div>\n'
        '%s\n'
        '    </div>\n'
        '  </section>\n'
    ) % (
        _lang('Checked 10 December 2026', '核对日期：2026 年 12 月 10 日'),
        _lang('The questions that cost people money or a wasted morning, written out once and kept current. '
              'Prices and opening hours are checked against the official source, not another blog.',
              '我们把最容易让人破财、或白跑一个上午的问题写清楚，只写一次、持续更新。价格与开放时间都对照官方来源，而不是抄别的博客。',
              prose=True),
        '\n'.join(rows),
        _lang('Before you fly', '出发前'),
        _lang('The map and the tickets', '地图与门票'),
        _lang('Free 4K map', '免费 4K 地图'), _lang('Tickets & tours', '门票与一日游'),
        MAP_CARD)
    seo = seo_block(title, desc, url, '首尔攻略 — 退税、机场换钱、宫殿开放时间、末班车 | Seoul in Pocket')
    cta = ('<a class="btn-hero btn-hero--solid" href="/guides/tax-refund/">%s</a>\n'
           '      <a class="btn-hero" href="/itinerary/3-days/">%s</a>'
           % (_lang('Start with tax refund', '先看退税'), _lang('The 3-day plan', '三日路线')))
    page = _page(seo, 'Guides · Winter 2026',
                 _lang('Guides · Seoul in Pocket', '攻略 · Seoul in Pocket'),
                 _lang('The long answers, <em>in one place</em>.', '长答案，<em>都在这里</em>。'),
                 _lang('Four guides and a three-day plan. Each one is the answer we end up sending a friend, '
                       'with the booking for whatever it mentions.',
                       '四篇攻略加一份三日行程。每一篇都是我们会发给朋友的那种答案，并附上文中提到的预订。',
                       prose=True),
                 cta, main, '/guides/', _jsonld(title, desc, url))
    (ROOT / 'guides' / 'index.html').write_text(page, encoding='utf-8')
    print('guides index built')


if __name__ == '__main__':
    for page in PAGES:
        n = build_category(page)
        print(f"{page['slug']}: {n} cards")
    build_map_page()
    print('map page built')
    build_legal('about', 'About Seoul in Pocket — who makes this list', 'Who makes the Seoul in Pocket list, how the 101 picks are chosen, how often it is updated and how the site makes money.', ABOUT_BODY, '关于 Seoul in Pocket — 这份清单是谁做的')
    build_legal('privacy', 'Privacy policy — Seoul in Pocket', 'What Seoul in Pocket collects: Google Analytics, the newsletter box, partner cookies and how to opt out.', PRIVACY_BODY, '隐私政策 — Seoul in Pocket')
    print('about + privacy built')
    build_guides()
    build_guides_index()
    if MISSING_CARDS:
        print('WARNING: cards not found in index.html — ' + '; '.join(MISSING_CARDS))
    build_sitemap()
    print('sitemap written')
