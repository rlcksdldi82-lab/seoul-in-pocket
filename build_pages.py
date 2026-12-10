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


def seo_block(title, desc, url):
    return f'''  <!-- SEO:BEGIN -->
  <title>{title}</title>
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
    s = SEO_RE.sub(lambda m: seo_block(page['title'], page['desc'], SITE + '/' + page['slug'] + '/'), s, count=1)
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
        SITE + '/map/'), s, count=1)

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
<html lang="en" data-lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
  <title>{title}</title>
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
        <p class="footer-copy">© 2026 Seoul in Pocket · Affiliate partner of Creatrip &amp; Klook · <a href="https://policies.google.com/technologies/partner-sites" target="_blank" rel="noopener" style="color:inherit;text-decoration:underline;text-underline-offset:2px">Google Analytics is used on this site ↗</a></p>
      </div>
    </footer>
  </div>

  <script>
    (function () {{
      var zh = false;
      function apply() {{
        document.documentElement.setAttribute('data-lang', zh ? 'zh' : 'en');
        document.querySelectorAll('[data-zh]').forEach(function (el) {{
          el.textContent = el.getAttribute(zh ? 'data-zh' : 'data-en');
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


def build_legal(slug, title, desc, body):
    s = INDEX
    style = re.search(r'  <style>\n(.*?)\n  </style>', s, re.S).group(1)
    gtag = re.search(r'  <script>\n    \(function \(\) \{\n      var q = location.search.*?  </script>', s, re.S).group(0)
    html_out = LEGAL_SHELL.format(
        title=title, desc=desc, url=SITE + '/' + slug + '/', style=style, gtag=gtag, body=body)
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
        <li data-en="The list holds about a hundred picks on purpose. A new one goes in only when it replaces something weaker." data-zh="清单故意保持在一百个左右。只有当新推荐比现有某个更好时，才会替换进来。">The list holds about a hundred picks on purpose. A new one goes in only when it replaces something weaker.</li>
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
    ]
    body = '\n'.join(
        '  <url>\n    <loc>%s%s</loc>\n    <lastmod>2026-12-10</lastmod>\n    <changefreq>%s</changefreq>\n    <priority>%s</priority>\n  </url>'
        % (SITE, path, freq, prio) for path, prio, freq in urls)
    (ROOT / 'sitemap.xml').write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + body + '\n</urlset>\n', encoding='utf-8')


if __name__ == '__main__':
    for page in PAGES:
        n = build_category(page)
        print(f"{page['slug']}: {n} cards")
    build_map_page()
    print('map page built')
    build_legal('about', 'About Seoul in Pocket — who makes this list', 'Who makes the Seoul in Pocket list, how the hundred picks are chosen, how often it is updated and how the site makes money.', ABOUT_BODY)
    build_legal('privacy', 'Privacy policy — Seoul in Pocket', 'What Seoul in Pocket collects: Google Analytics, the newsletter box, partner cookies and how to opt out.', PRIVACY_BODY)
    print('about + privacy built')
    build_sitemap()
    print('sitemap written')
