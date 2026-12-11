# -*- coding: utf-8 -*-
"""Content for the P2 pages: four guides and the three-day itinerary.

Every block carries English and Chinese in the same dict, and build_pages.py turns each
pair into <span class="lang-en"> / <span class="lang-zh"> so the page switches language
without any per-string JavaScript. Facts were checked on 10 December 2026 against:
  · Korea Customs Service / 외국인관광객 등에 대한 부가가치세 및 개별소비세 특례규정
  · 국가유산청 궁능유적본부 (royal.khs.go.kr) — hours, closing days, fees
  · 인천국제공항 (airport.kr) — exchange counters, AREX timetable, limousine fares
  · 서울시 물가정보 — subway ₩1,550, taxi ₩4,800 + night surcharge
  · WOWPASS FAQ and card terms (balance limit from 25 Nov 2026)
Prices on the cards themselves are not written here: the cards are pulled live from
index.html by product name, so the daily link check keeps them current.
"""

# ── Guide 1 · tax refund ────────────────────────────────────────────────────
TAX_REFUND = dict(
    blurb_en='₩15,000 minimum, under ₩1,000,000 at the till, three months to leave — and why clinic refunds stopped in 2026.',
    blurb_zh='每张小票 1.5 万韩元起、收银台单笔低于 100 万、三个月内离境 —— 以及 2026 年起诊所退税为什么停了。',
    slug='tax-refund',
    num='01',
    nav_en='Tax refund', nav_zh='退税',
    title='Korea tax refund 2026 — the ₩15,000 rule, at the till or at the airport | Seoul in Pocket',
    desc='How the Korean VAT refund works in 2026: ₩15,000 minimum per receipt, immediate refund '
         'under ₩1,000,000 at the counter, ₩5,000,000 per trip, the airport desk order, and what no '
         'longer qualifies (clinic and cosmetic procedures ended 31 December 2025).',
    badge_en='Guide 01 · Money back', badge_zh='攻略 01 · 退税',
    h1_en='<em>Tax refund</em>, without the airport panic.',
    h1_zh='<em>退税</em>，别在机场慌。',
    lede_en='Korea gives the 10% VAT back on most of what you buy and take home. The floor is ₩15,000 '
            'per receipt, the till can only refund under ₩1,000,000, and you have three months to leave '
            'the country with the goods. This is the whole system, in the order you meet it.',
    lede_zh='在韩国，大部分买下并带出境的商品都能退回 10% 增值税。每张小票满 1.5 万韩元起，'
            '收银台即时退税单笔须低于 100 万韩元，且必须在三个月内带着商品离境。下面按你会遇到的顺序，把整套流程讲清楚。',
    meta_en='Checked 10 December 2026 · Korea Customs Service guidance and the VAT special rules for foreign tourists',
    meta_zh='核对日期：2026 年 12 月 10 日 · 依据韩国关税厅指南与《外国游客增值税特例规定》',
    blocks=[
        {'t': 'p', 'en': 'The short version: shop where you see a <strong>TAX FREE</strong> sign, hand over your '
                          'passport at the till, and the cashier takes the tax off the price before you pay. '
                          'Anything the till cannot handle becomes a paper slip you claim before you fly.',
         'zh': '一句话版本：在门口有 <strong>TAX FREE</strong> 标志的店，结账时出示护照，收银员会在你付款前直接扣掉税金。'
               '收银台处理不了的金额会给你一张退税单，离境前再办理。'},
        {'t': 'h2', 'en': 'Three ways to get the money', 'zh': '三种拿回钱的方式'},
        {'t': 'facts', 'rows': [
            ('At the till', '收银台即时退税', 'Before you pay — the tax is already off the price', '付款前直接少付，税金当场扣掉'),
            ('In town', '市区退税', 'Before you fly, at a refund counter or kiosk with the shop’s slip', '离境前，用店里的退税单到市区退税点或机器办理'),
            ('At the airport', '机场退税', 'On departure day, after the customs check', '离境当天，海关确认之后办理'),
        ]},
        {'t': 'facts', 'rows': [
            ('Minimum', '最低金额', '₩15,000 per receipt, tax included', '每张小票 1.5 万韩元（含税）'),
            ('At the till', '收银台上限', 'One receipt under ₩1,000,000; ₩5,000,000 in total per trip', '单张小票低于 100 万韩元；每人每次入境合计 500 万韩元'),
            ('In town', '市区上限', 'One receipt up to ₩6,000,000', '单张小票最多 600 万韩元'),
            ('Deadline', '期限', 'Leave Korea within 3 months of the purchase, goods unused', '购买后 3 个月内离境，商品未使用'),
        ]},
        {'t': 'callout',
         'en': 'The ₩15,000 floor has been the rule since 1 January 2024 — a lot of older blog posts still say '
               '₩30,000. The ₩1,000,000 and ₩5,000,000 ceilings came up to their current level on the same date.',
         'zh': '1.5 万韩元的下限从 2024 年 1 月 1 日起就是规定 —— 很多旧攻略还写着 3 万韩元。'
               '100 万韩元和 500 万韩元的额度也是同一天调整到现在的水平。'},
        {'t': 'h2', 'en': 'Who can claim it', 'zh': '谁可以退'},
        {'t': 'html',
         'en': '<ul>'
               '<li>Foreign nationals staying in Korea for less than six months, not working or doing business here.</li>'
               '<li>Overseas Koreans who have lived abroad for at least two years and are visiting for three months or less.</li>'
               '<li>Not eligible: diplomats, stationed military personnel, anyone on a longer stay, and purchases made in a company’s name or through an agent.</li>'
               '<li>Bring the original passport — a photo of it on your phone is not enough, because the shop scans the document.</li>'
               '</ul>',
         'zh': '<ul>'
               '<li>在韩国停留不满 6 个月、且不在韩国工作或经商的外国人。</li>'
               '<li>在海外居住满 2 年、本次停留不超过 3 个月的海外韩人。</li>'
               '<li>不能退：外交人员、驻韩军人、长期停留者，以及以公司名义或通过代办购买的商品。</li>'
               '<li>必须带护照原件 —— 手机里的照片不行，店里要扫护照。</li>'
               '</ul>'},
        {'t': 'h2', 'en': 'At the till, in four steps', 'zh': '收银台退税，四步'},
        {'t': 'steps',
         'en': ['Shop at a store with a TAX FREE / Tax Refund sticker, or ask at the counter before you pay.',
                'Show your passport. The cashier scans it and checks your remaining allowance for this trip.',
                'Keep one receipt under ₩1,000,000 including tax. At exactly ₩1,000,000 it stops being a till refund.',
                'Pay the reduced price and keep the refund slip — customs may want it on the way out.'],
         'zh': ['在有 TAX FREE / Tax Refund 标志的店购物，或在付款前先问收银台。',
                '出示护照。收银员会扫描护照，并确认你本次入境的剩余额度。',
                '单张小票含税金额须低于 100 万韩元。刚好 100 万韩元就不能在收银台退了。',
                '按折后价付款，并保留退税单 —— 出境时海关可能会看。']},
        {'t': 'callout',
         'en': 'One receipt, one calculation. Three ₩6,000 items paid separately get nothing; the same ₩18,000 '
               'paid together is a refund. Never split one purchase into two receipts to slip under a limit — '
               'shops can lose their tax-free licence for that.',
         'zh': '一张小票算一次。三件 6,000 韩元的商品分开付，一分钱都退不到；合成一张 18,000 韩元的就能退。'
               '千万不要为了压低金额而把一笔消费拆成两张小票 —— 店家可能因此被取消退税资格。'},
        {'t': 'h2', 'en': 'How much actually comes back', 'zh': '实际能退回多少'},
        {'t': 'p', 'en': 'The VAT inside a Korean price is one eleventh of it — ₩9,090 on a ₩100,000 receipt. '
                          'The refund operator keeps a fee, so you see roughly ₩6,000–7,500 of that. '
                          'Plan on about 5–8% of the receipt, and treat it as a discount rather than a windfall.',
         'zh': '韩国标价里的增值税约为价格的十一分之一 —— 10 万韩元的小票里有 9,090 韩元税。'
               '退税公司会收一点手续费，所以你实际拿到大约 6,000–7,500 韩元。按小票金额的 5–8% 估算，'
               '把它当作折扣，而不是意外之财。'},
        {'t': 'h2', 'en': 'At the airport: the order matters', 'zh': '机场退税：顺序很重要'},
        {'t': 'p', 'en': 'Incheon’s refund desks and kiosks are in the departure hall on level 3, before security. '
                          'The mistake people make is checking a bag that holds the goods and then being asked to show them.',
         'zh': '仁川机场的退税柜台和退税机在 3 楼出发大厅、安检之前。最常见的失误是：把装着商品的行李先托运了，'
               '结果被要求出示商品。'},
        {'t': 'steps',
         'en': ['Arrive three hours early if any single receipt is ₩1,000,000 or more — those need a customs stamp.',
                'Do the refund step <strong>before</strong> you check the bag that holds the shopping.',
                'At the kiosk, scan your passport and each refund slip. The screen shows the amount in won.',
                'Choose cash (won, dollars, yen or yuan) or a card refund. Cash at the counter is instant; card refunds take a few weeks.',
                'Then check in, go through security, and spend the won you just got.'],
         'zh': ['如果有一张 100 万韩元以上的小票，请提前 3 小时到机场 —— 这种需要海关盖章。',
                '先办理退税，<strong>再</strong>托运装着商品的行李。',
                '在退税机上扫描护照和每一张退税单，屏幕会显示可退韩元金额。',
                '选择现金（韩元、美元、日元、人民币）或退回银行卡。柜台现金当场拿到，退卡需要几周。',
                '然后办登机、过安检，把刚拿到的韩元花掉。']},
        {'t': 'p', 'en': 'Goods have to be unused and packed so a customs officer can look at them. If you post the '
                          'refund slip instead, or forget the customs step on a big-ticket receipt, the refund can be cancelled.',
         'zh': '商品必须未使用、且方便海关查看。如果是邮寄退税单，或大额小票忘了海关确认，退税款可能被取消。'},
        {'t': 'h2', 'en': 'What stopped qualifying in 2026', 'zh': '2026 年起不再能退的项目'},
        {'t': 'p', 'en': 'The VAT refund on <strong>medical and cosmetic procedures</strong> — skin clinics, surgery, '
                          'non-surgical treatments — ended on 31 December 2025. A bill to bring it back has been '
                          'tabled in the National Assembly, but as of December 2026 it has not passed. If a clinic '
                          'still advertises “10% VAT refund”, ask them to show you the current rule.',
         'zh': '<strong>医疗与美容项目</strong>的增值税退税（皮肤科、整形、非手术项目）已于 2025 年 12 月 31 日结束。'
               '国会已有恢复该制度的法案，但截至 2026 年 12 月尚未通过。如果哪家诊所还在宣传“退 10% 增值税”，'
               '请让对方出示现行规定。'},
        {'t': 'html',
         'en': '<p>Also excluded:</p><ul>'
               '<li>Services — massages, spa treatments, restaurant meals, hotel nights, tours.</li>'
               '<li>Anything you open or use before leaving, clothes worn out of the shop included.</li>'
               '<li>Tobacco, weapons, cultural assets, addictive medicines, and anything already bought duty-free.</li>'
               '<li>Goods bought more than three months before departure, or goods you leave in Korea.</li>'
               '</ul>',
         'zh': '<p>同样不能退的还有：</p><ul>'
               '<li>服务类 —— 按摩、SPA、餐厅、酒店住宿、一日游。</li>'
               '<li>离境前已开封或使用的商品，包括穿出店门的衣服。</li>'
               '<li>烟草、武器、文物、成瘾性药品，以及已在免税店购买的商品。</li>'
               '<li>离境前三个月以上购买的商品，或留在韩国不带走的东西。</li>'
               '</ul>'},
        {'t': 'picks', 'en': 'The airport half of the trip', 'zh': '机场那一段',
         'items': ['WOWPASS: Prepaid Card for Cashless Payment in Korea',
                   'T-money Card, Ready at Incheon Airport',
                   'AREX Incheon Airport Express Voucher',
                   'Incheon Airport Limousine Bus Ticket']},
        {'t': 'p', 'en': 'If you are shopping beauty, the <a href="/beauty/">K-Beauty shelf</a> lists the clinics and '
                          'salons foreigners actually book — note that those are services, so no VAT refund.',
         'zh': '如果你要买美妆，<a href="/beauty/">医美美妆页</a>整理了外国人真正会预约的诊所与发廊 —— 请注意这些属于服务，不能退税。'},
    ],
    related=[('/beauty/', 'K-Beauty', '医美美妆'), ('/deals/', 'Deals this week', '本周优惠'),
             ('/guides/airport-exchange/', 'Airport money', '机场换钱')],
)

# ── Guide 2 · airport money ─────────────────────────────────────────────────
AIRPORT_MONEY = dict(
    blurb_en='The 24-hour counters at T1 and T2, WOWPASS fees and limits, what a T-money card costs, how much cash to carry.',
    blurb_zh='T1、T2 的 24 小时窗口、WOWPASS 的费用与额度、T-money 卡多少钱、该带多少现金。',
    num='02',
    slug='airport-exchange',
    nav_en='Airport money', nav_zh='机场换钱',
    title='Money at Incheon Airport — exchange counters, WOWPASS, T-money (2026) | Seoul in Pocket',
    desc='Where the exchange counters are at Incheon T1 and T2 and which are open 24 hours, how WOWPASS '
         'works in 2026 (fees, limits, the CU kiosk that only takes won), what a T-money card costs, and how '
         'much cash a three-day trip really needs.',
    badge_en='Guide 02 · First hour', badge_zh='攻略 02 · 落地第一小时',
    h1_en='Money, sorted <em>before the taxi</em>.',
    h1_zh='<em>上车之前</em>，把钱弄好。',
    lede_en='You land with a foreign card, a suitcase and no won. Twelve minutes later you can have cash, a transit '
            'card and a way into the city — if you know which counter to walk to and which one to skip.',
    lede_zh='落地时你只有外国银行卡、一只行李箱和零韩元。十二分钟后，你就能拿到现金、交通卡和进城的车票 —— '
            '前提是知道该走哪个窗口、跳过哪个。',
    meta_en='Checked 10 December 2026 · Incheon Airport facility list, WOWPASS card terms, Seoul fare table',
    meta_zh='核对日期：2026 年 12 月 10 日 · 依据仁川机场设施信息、WOWPASS 卡条款、首尔运费表',
    blocks=[
        {'t': 'h2', 'en': 'The first thirty minutes', 'zh': '落地后的三十分钟'},
        {'t': 'steps',
         'en': ['Walk out of arrivals and find a bank counter on the same floor. Incheon’s best ones are open 24 hours.',
                'Change what you need for two days — ₩50,000 to ₩100,000 — not your whole budget.',
                'Buy a T-money card at the CU or GS25 and load ₩20,000–30,000 on it.',
                'Take the AREX train or the limousine bus into town and keep the receipt for nothing in particular.'],
         'zh': ['出关后就在同一层找银行窗口。仁川最好的几个窗口是 24 小时营业的。',
                '只换两天的量 —— 5 万到 10 万韩元 —— 不要一次把预算全换掉。',
                '在 CU 或 GS25 买一张 T-money 卡，并充值 2–3 万韩元。',
                '坐机场铁路或机场大巴进城。']},
        {'t': 'facts', 'rows': [
            ('T1 arrivals', '第 1 航站楼到达层', '24h counters at exits 6 and 11 (Woori Bank); KB at exit 9 06:00–22:00; Hana at exit 4 06:00–22:00', '6 号与 11 号出口的友利银行 24 小时；9 号出口 KB 银行 06:00–22:00；4 号出口韩亚银行 06:00–22:00'),
            ('T2 arrivals', '第 2 航站楼到达层', '24h Woori counter at exit 7; KB between exits 1 and 2, Hana at exits 4 and 10 (06:00–22:00)', '7 号出口友利银行 24 小时；1–2 号出口之间 KB、4 号与 10 号出口韩亚银行（06:00–22:00）'),
            ('ATMs', 'ATM', 'Global ATMs on the same floor, 24h; your bank’s foreign fee applies', '同一层有 24 小时环球 ATM，按你发卡行的境外手续费计算'),
        ]},
        {'t': 'p', 'en': 'Airport counters are convenient, not cheap: expect a spread of a few percent. If you are changing '
                          'a large amount in US dollars, the private booths around Myeongdong usually beat the airport by '
                          '1–3%. Change a little at the airport and the rest in town.',
         'zh': '机场窗口方便，但不便宜：买卖差价通常有几个百分点。如果要换较大金额的美元，明洞一带的私人兑换所通常比机场好 1–3%。'
               '机场少换一点，其余进城再换。'},
        {'t': 'callout',
         'en': 'Do not buy won back at the airport on the way home. You lose the spread twice in one trip, and the '
               'arrival counters are the busiest, worst-priced place to do it.',
         'zh': '回程时不要在机场把韩元换回去。一趟旅程里会吃两次差价，而且到达层的窗口是价格最差、人最多的地方。'},
        {'t': 'h2', 'en': 'WOWPASS in 2026: what changed', 'zh': '2026 年的 WOWPASS 有什么变化'},
        {'t': 'p', 'en': 'WOWPASS is a prepaid won card for visitors: a machine scans your passport, you feed in foreign '
                          'cash, and it comes out as a won balance you can tap anywhere cards work. There is no exchange '
                          'fee on top of the rate, and the rate is usually better than the airport counter.',
         'zh': 'WOWPASS 是给游客用的韩元预付卡：机器扫描护照，你放入外币现金，换成可刷卡的韩元余额。'
               '汇率之外不收兑换手续费，汇率通常比机场窗口好。'},
        {'t': 'facts', 'rows': [
            ('Card fee', '发卡费', '₩5,000–6,000 one time, not refundable (the current FAQ lists ₩6,000; promos often waive it)', '一次性 5,000–6,000 韩元，不退（现行 FAQ 写 6,000 韩元；活动常免）'),
            ('Currencies', '支持币种', '16 currencies of banknotes, including USD, JPY, EUR, TWD, CNY, HKD, SGD', '支持 16 种纸币，含美元、日元、欧元、台币、人民币、港币、新币'),
            ('Cash top-up', '现金充值', 'Free at the machine; ₩2,000,000 a day, ₩10,000,000 in seven days', '机器充值免手续费；每日 200 万、每周 1,000 万韩元'),
            ('Balance limit', '余额上限', '₩500,000 on a kiosk-issued card; ₩1,000,000 after a passport and face check in the app (terms in force since 25 Nov 2026)', '机器发卡默认 50 万韩元；在 App 完成护照与人脸核验后可提到 100 万韩元（2026 年 11 月 25 日起生效的条款）'),
            ('Withdrawal', '取现', '₩1,000 per withdrawal, up to ₩100,000 at a time', '每次手续费 1,000 韩元，单次最多 10 万韩元'),
        ]},
        {'t': 'callout',
         'en': 'The WOWPASS machines inside Incheon T1 and T2 are in the CU convenience stores and take <strong>won cash '
               'only</strong> — they will not exchange your dollars. Change money at a bank counter first, or use a machine '
               'in Seoul (Gimpo Airport’s machine does everything).',
         'zh': '仁川 T1、T2 的 WOWPASS 机器设在 CU 便利店里，<strong>只收韩元现金</strong>，不能把美元换进去。'
               '先在银行窗口换钱，或到首尔再找机器（金浦机场的机器功能齐全）。'},
        {'t': 'h2', 'en': 'T-money: the card you will use every day', 'zh': 'T-money：每天都会用的那张卡'},
        {'t': 'p', 'en': 'A T-money card costs ₩2,500 at any convenience store (some tourist designs are ₩4,000) and you load '
                          'it with cash at the counter or at a station machine. It pays for the subway, city buses, the airport '
                          'train and most taxis, and it is the difference between ₩1,550 and ₩1,650 on every subway ride.',
         'zh': 'T-money 卡在任何便利店 2,500 韩元（部分观光设计款 4,000 韩元），在柜台或地铁站机器用现金充值。'
               '可用于地铁、市内公交、机场铁路和大部分出租车；刷卡地铁每次 1,550 韩元，现金则要 1,650 韩元。'},
        {'t': 'facts', 'rows': [
            ('Subway', '地铁', '₩1,550 with a card, ₩1,650 in cash (10 km base)', '刷卡 1,550 韩元，现金 1,650 韩元（10 公里内）'),
            ('Transfers', '换乘', 'Bus ↔ subway free within 30 minutes — 60 minutes between 21:00 and 07:00', '公交与地铁 30 分钟内换乘免费 —— 21:00 至次日 07:00 为 60 分钟'),
            ('Refund', '退卡', 'Return the card at a convenience store before you fly: balance back minus ₩500, in cash', '回国前在便利店退卡：余额扣除 500 韩元后以现金退还'),
        ]},
        {'t': 'p', 'en': 'Some souvenir T-money cards cannot be refunded — check before you pick the pretty one. And a '
                          'balance left on the card is not lost money: the convenience store gives it back in won.',
         'zh': '部分纪念款 T-money 不能退款 —— 挑好看的那张之前先问清楚。卡里的余额不会浪费：便利店会用韩元退给你。'},
        {'t': 'h2', 'en': 'How much cash, really', 'zh': '到底要带多少现金'},
        {'t': 'p', 'en': 'Korea is close to cashless: cards work in taxis, cafés, markets and most small shops. Cash matters '
                          'for street food, some traditional markets, temple donation boxes, and the occasional shop that '
                          'will not take a foreign card. Three days: ₩50,000–100,000 in cash, everything else on a card.',
         'zh': '韩国几乎无现金化：出租车、咖啡店、市场、大多数小店都能刷卡。真正需要现金的是路边摊、部分传统市场、'
               '寺庙功德箱，以及少数不收外国卡的店。三天行程带 5–10 万韩元现金，其余刷卡即可。'},
        {'t': 'h2', 'en': 'Changing money in Myeongdong', 'zh': '在明洞换钱'},
        {'t': 'p', 'en': 'The private exchange booths around Myeongdong Station and the Chinese embassy building generally '
                          'beat bank and airport rates on US dollars, especially for clean $100 notes. Bring unmarked, untorn '
                          'notes; a passport is sometimes asked for, and the booths close in the evening.',
         'zh': '明洞站与中国大使馆一带的私人兑换所，美元汇率通常好于银行和机场，尤其是干净的 100 美元纸币。'
               '请带无涂写、无破损的纸币；偶尔会被要求出示护照；这些兑换所晚上会关门。'},
        {'t': 'picks', 'en': 'Book before you land', 'zh': '落地前先订好',
         'items': ['WOWPASS: Prepaid Card for Cashless Payment in Korea',
                   'T-money Card, Ready at Incheon Airport',
                   'AREX Incheon Airport Express Voucher',
                   'Incheon Airport Limousine Bus Ticket',
                   '5G eSIM South Korea | SKT']},
    ],
    related=[('/guides/last-train/', 'Last train & night buses', '末班车与夜间巴士'),
             ('/guides/tax-refund/', 'Tax refund', '退税'),
             ('/map/', 'The Seoul Pocket Map', '首尔口袋地图')],
)

# ── Guide 3 · palace hours ─────────────────────────────────────────────────
PALACE_HOURS = dict(
    blurb_en='Three palaces close Monday, two close Tuesday. Winter hours, ₩6,000 combined ticket, free entry in hanbok.',
    blurb_zh='三座宫周一休、两座周二休。冬季时间、6,000 韩元通票、穿韩服免费入场。',
    num='03',
    slug='palace-hours',
    nav_en='Palace hours', nav_zh='宫殿时间',
    title='Seoul’s five palaces in 2026 — closing days, hours, tickets and hanbok | Seoul in Pocket',
    desc='Gyeongbokgung closes Tuesdays; Changdeokgung, Changgyeonggung and Deoksugung close Mondays. '
         'Winter hours, ticket prices, the ₩6,000 combined ticket, free entry in hanbok, and how to book '
         'Changdeokgung’s Secret Garden.',
    badge_en='Guide 03 · Palaces', badge_zh='攻略 03 · 宫殿',
    h1_en='The palace is <em>closed today</em>.',
    h1_zh='今天，宫殿<em>关门</em>。',
    lede_en='Seoul’s palaces split their days off: three shut on Monday, two on Tuesday. Turn up on the wrong day and '
            'you walk forty minutes to a locked gate. Here are the hours, the prices and the two bookings that need planning.',
    lede_zh='首尔的宫殿休日分成两拨：三座周一休，两座周二休。走错一天，你会走四十分钟到一扇锁着的门前。'
            '下面是开放时间、门票价格，以及两项需要提前规划的预约。',
    meta_en='Checked 10 December 2026 · 국가유산청 궁능유적본부 (Royal Palaces and Tombs Center) official hours and fees',
    meta_zh='核对日期：2026 年 12 月 10 日 · 依据韩国国家遗产厅宫陵遗址本部官方时间与票价',
    blocks=[
        {'t': 'h2', 'en': 'Which day each palace closes', 'zh': '哪座宫哪天休息'},
        {'t': 'facts', 'rows': [
            ('Mondays', '周一休', 'Changdeokgung, Changgyeonggung, Deoksugung, the royal tombs, Sungnyemun (Namdaemun)', '昌德宫、昌庆宫、德寿宫、朝鲜王陵、崇礼门（南大门）'),
            ('Tuesdays', '周二休', 'Gyeongbokgung, Jongmyo, Chilgung', '景福宫、宗庙、七宫'),
            ('If a holiday lands on it', '若遇公休日', 'The palace opens that day and closes on the next non-holiday day instead', '当天照常开放，改为下一个非公休日休息'),
        ]},
        {'t': 'callout',
         'en': 'The practical rule: Monday is Gyeongbokgung day, Tuesday is Changdeokgung day. If your only full day in '
               'Seoul is a Monday, go to Gyeongbokgung and Bukchon; on a Tuesday, go to Changdeokgung and Insadong.',
         'zh': '实用规则：周一去景福宫，周二去昌德宫。如果你在首尔只有一天完整时间 —— 周一就去景福宫和北村，'
               '周二就去昌德宫和仁寺洞。'},
        {'t': 'h2', 'en': 'Hours, palace by palace', 'zh': '各宫开放时间'},
        {'t': 'facts', 'rows': [
            ('Gyeongbokgung', '景福宫', 'Nov–Feb 09:00–17:00 (last entry 16:00) · Mar–May & Sep–Oct 09:00–18:00 · Jun–Aug 09:00–18:30', '11–2 月 09:00–17:00（16:00 停止入场）· 3–5 月、9–10 月 09:00–18:00 · 6–8 月 09:00–18:30'),
            ('Changdeokgung', '昌德宫', 'Nov–Jan 09:00–17:30 (last entry 16:30) · Feb–May & Sep–Oct 09:00–18:00 · Jun–Aug 09:00–18:30', '11–1 月 09:00–17:30（16:30 停止入场）· 2–5 月、9–10 月 09:00–18:00 · 6–8 月 09:00–18:30'),
            ('Changgyeonggung', '昌庆宫', '09:00–21:00 all year (last entry 20:00)', '全年 09:00–21:00（20:00 停止入场）'),
            ('Deoksugung', '德寿宫', '09:00–21:00 all year (last entry 20:00)', '全年 09:00–21:00（20:00 停止入场）'),
            ('Jongmyo', '宗庙', 'Nov–Jan 09:00–17:30 · Feb–May & Sep–Oct 09:00–18:00 · Jun–Aug 09:00–18:30 (free walking on Sat, Sun, holidays and Wednesdays; guided slots only on Mon, Thu, Fri)', '11–1 月 09:00–17:30 · 2–5 月、9–10 月 09:00–18:00 · 6–8 月 09:00–18:30（周六、周日、公休日与周三可自由参观；周一、周四、周五仅限定时解说参观）'),
        ]},
        {'t': 'p', 'en': 'Closing time is not the last useful hour. Staff start moving people out 30 minutes before closing, '
                          'and last entry is a full hour before that. In December the sun is down by 17:20, so the good '
                          'light on Gyeongbokgung’s Gyeonghoeru pavilion is between 14:00 and 16:00.',
         'zh': '闭园时间不等于还能好好看的时间。闭园前 30 分钟开始清场，而停止入场还要再早一小时。'
               '12 月大约 17:20 就天黑，景福宫庆会楼最好的光在 14:00 到 16:00 之间。'},
        {'t': 'h2', 'en': 'Tickets', 'zh': '门票'},
        {'t': 'facts', 'rows': [
            ('Gyeongbokgung', '景福宫', '₩3,000 adult (foreign visitors 19–64)', '成人 3,000 韩元（外国游客 19–64 岁）'),
            ('Changdeokgung', '昌德宫', '₩3,000; Secret Garden (Huwon) ₩5,000 extra and needs a palace ticket too', '3,000 韩元；后苑另收 5,000 韩元，且需同时持有宫殿门票'),
            ('Changgyeonggung · Deoksugung · Jongmyo', '昌庆宫·德寿宫·宗庙', '₩1,000 each', '各 1,000 韩元'),
            ('Combined ticket', '通票', '₩6,000 for the four palaces plus Jongmyo, one visit each, valid six months', '6,000 韩元，四大宫加宗庙各一次，六个月内有效'),
            ('Free entry', '免费入场', 'Under 19 and 65+ (ID), anyone wearing hanbok, and every Wednesday except Gyeongbokgung and the Secret Garden', '18 岁及以下、65 岁以上（需证件）、穿韩服者，以及每周三（景福宫与后苑除外）'),
        ]},
        {'t': 'p', 'en': 'The ₩6,000 combined ticket pays for itself at the third palace and is sold at any of the five ticket '
                          'offices. It is also the cheapest way to see two palaces in one day — Gyeongbokgung in the morning, '
                          'Changdeokgung after lunch, a 20-minute walk between them.',
         'zh': '6,000 韩元的通票看到第三座宫就回本，五个售票处都能买。它也是一天看两座宫最便宜的方式 —— '
               '上午景福宫、午后昌德宫，两处步行约 20 分钟。'},
        {'t': 'h2', 'en': 'Hanbok: wear it and the gate is free', 'zh': '韩服：穿上就免门票'},
        {'t': 'p', 'en': 'Anyone in hanbok enters free, whatever their nationality — that is the actual rule, not a tourist '
                          'promotion. Rental shops cluster around Gyeongbokgung station and the west gate; a basic two-hour '
                          'rental starts around ₩10,000, and ₩25,000–35,000 buys hair styling and a bag. Shops open at 09:00 '
                          'and the good ones are booked out on weekends.',
         'zh': '穿韩服者不分国籍一律免费 —— 这是正式规定，不是旅游促销。租借店集中在景福宫站和西门一带；'
               '基本两小时约 1 万韩元起，2.5–3.5 万韩元可含发型和手袋。店家 09:00 开门，周末好店会被订满。'},
        {'t': 'p', 'en': 'Two things nobody tells you: the palace stone paths are uneven, so bring flat shoes; and in winter '
                          'the hanbok skirt is warmer than it looks, but the walk between Gyeongbokgung and Bukchon is '
                          'uphill in places.',
         'zh': '两个没人提醒的细节：宫内石板路不平，请穿平底鞋；冬天韩服裙子比看起来暖和，'
               '但从景福宫走到北村有几段上坡。'},
        {'t': 'h2', 'en': 'The one booking that sells out', 'zh': '唯一会卖完的预约'},
        {'t': 'p', 'en': 'Changdeokgung’s Secret Garden (Huwon) is a separate, timed, guided walk — not part of the palace '
                          'ticket. In December and January the English tour leaves at 10:30, 11:30 and 14:30, and each slot '
                          'is capped. Online booking opens six days ahead at 10:00; the rest is sold at the gate from 09:00. '
                          'Spring and autumn sell out within minutes.',
         'zh': '昌德宫后苑（秘苑）是单独收费、定时、需随解说员进入的路线，不含在宫殿门票里。12–1 月的英语场次为 10:30、11:30、14:30，'
               '每场限人数。网上预约在参观日前 6 天 10:00 开放，其余名额当天 09:00 起现场发售。春秋两季几分钟内售完。'},
        {'t': 'h2', 'en': 'The guard ceremony, and the evening openers', 'zh': '换岗仪式与夜间开放'},
        {'t': 'p', 'en': 'Gyeongbokgung’s royal guard changing ceremony runs at 10:00 and 14:00 at Gwanghwamun, about 20 '
                          'minutes, free, and not on Tuesdays. The 09:35 public training just inside the gate is the quieter '
                          'photo. For an evening palace, Deoksugung and Changgyeonggung stay open until 21:00 all year; '
                          'Gyeongbokgung’s night opening is a separate seasonal programme with its own booking, not a '
                          'year-round late closing.',
         'zh': '景福宫守门将换岗仪式在光化门 10:00 与 14:00 各一场，约 20 分钟，免费，周二不举行。'
               '门前 09:35 的公开训练人更少，更好拍照。想看夜间的宫殿，德寿宫与昌庆宫全年开放到 21:00；'
               '景福宫夜间开放是另行预约的季节性项目，不是全年延时。'},
        {'t': 'picks', 'en': 'Book the palace day', 'zh': '订好这一天的宫殿行程',
         'items': ['Gyeongbokgung Palace Admission',
                   'Hanbok Rental with Korean Hairstyling at Hanboknam Gyeongbokgung',
                   'YES Hanbok Rental Gyeongbokgung',
                   'Gyeongbokgung Guard Ceremony Half-Day Tour',
                   'Royal Palace & Seoul City Small-Group Tour',
                   'Discover Seoul Pass (eSIM included)']},
        {'t': 'p', 'en': 'The gate ticket is ₩3,000; the cards below are the online versions and tours, which cost a little '
                          'more and save you the ticket queue. If you plan four or more paid attractions, the Discover Seoul '
                          'Pass usually works out cheaper than buying each one.',
         'zh': '现场门票 3,000 韩元；下面这些卡片是在线票和含导览的产品，价格略高但省去排队。'
               '如果你打算去四个以上收费景点，Discover Seoul Pass 通常比单买便宜。'},
        {'t': 'p', 'en': 'More tickets — the airport train, theme parks, DMZ — sit on the <a href="/tickets/">Tickets &amp; '
                          'Tours shelf</a>, and the hanbok shops that photograph best are on the <a href="/kpop/">K-Pop '
                          'shelf</a>.',
         'zh': '机场铁路、主题乐园、DMZ 等更多门票在<a href="/tickets/">门票与一日游页</a>，最好拍的韩服店在<a href="/kpop/">K-Pop 打卡页</a>。'},
    ],
    related=[('/tickets/', 'Tickets & tours', '门票与一日游'), ('/kpop/', 'K-Pop & hanbok', 'K-Pop 打卡'),
             ('/itinerary/3-days/', 'The 3-day plan', '三日路线')],
)

# ── Guide 4 · last train ───────────────────────────────────────────────────
LAST_TRAIN = dict(
    blurb_en='When the subway stops, the last AREX to and from the airport, the 14 owl buses, and what a late taxi costs.',
    blurb_zh='地铁几点停、机场铁路往返末班、14 条深夜巴士，以及深夜出租车要多少钱。',
    num='04',
    slug='last-train',
    nav_en='Last train', nav_zh='末班车',
    title='Seoul last trains in 2026 — subway, AREX, night buses and taxis | Seoul in Pocket',
    desc='When Seoul’s subway stops (roughly 23:30–00:30 in the centre), the last AREX trains to and from '
         'Incheon Airport, the 14 owl buses that run all night for ₩2,500, and what a late taxi really costs.',
    badge_en='Guide 04 · After midnight', badge_zh='攻略 04 · 午夜之后',
    h1_en='The last train is <em>earlier than you think</em>.',
    h1_zh='末班车，<em>比你以为的早</em>。',
    lede_en='Seoul’s subway does not run all night. Miss the last train and the city offers three fallbacks: an owl bus, '
            'a taxi with a surcharge, or a café until 05:30. Here are the real numbers, and how to read a Korean last-train board.',
    lede_zh='首尔地铁不通宵。错过末班车，城市还有三种补救：猫头鹰巴士、加价的出租车，或者在咖啡店等到 5:30。'
            '下面是真实数字，以及怎么看懂韩国的末班车时刻表。',
    meta_en='Checked 10 December 2026 · AREX official timetable, Seoul night-bus table (Mar 2026), Seoul fare notice',
    meta_zh='核对日期：2026 年 12 月 10 日 · 依据机场铁路官方时刻表、首尔深夜巴士表（2026 年 3 月）、首尔运费公告',
    blocks=[
        {'t': 'h2', 'en': 'The numbers in one place', 'zh': '一张表看完',
         },
        {'t': 'facts', 'rows': [
            ('Subway, first train', '地铁首班', 'About 05:00–05:40 from the ends of each line; central stations fill in after that', '各线两端约 05:00–05:40 发出，市中心车站再晚一些'),
            ('Subway, last train', '地铁末班', 'Central stations roughly 23:30–00:30; the very last departures from line termini are around 00:30–01:00', '市中心车站约 23:30–00:30；各线终点站最晚约 00:30–01:00 发出'),
            ('AREX, airport → Seoul', '机场铁路 机场→首尔', 'Last train to Seoul Station: T2 23:32, T1 23:38. Later trains (23:50 / 23:56) stop at Digital Media City', '到首尔站末班：T2 23:32、T1 23:38。更晚的 23:50 / 23:56 只到数码媒体城'),
            ('AREX, Seoul → airport', '机场铁路 首尔→机场', 'Last all-stops train from Seoul Station 23:40; last non-stop express 23:00', '首尔站普通车末班 23:40；直达车末班 23:00'),
            ('Owl buses', '深夜巴士', '14 routes, about 23:00–06:00, ₩2,500 with a card', '14 条线路，约 23:00–06:00，刷卡 2,500 韩元'),
            ('Taxi', '出租车', 'Base ₩4,800; night surcharge 20% (22:00–23:00, 02:00–04:00) and 40% (23:00–02:00)', '起步 4,800 韩元；夜间加价 20%（22–23 时、02–04 时）与 40%（23–02 时）'),
        ]},
        {'t': 'h2', 'en': 'Reading a Korean last-train board', 'zh': '看懂末班车时刻表'},
        {'t': 'p', 'en': 'Two Korean words do most of the work: <strong>막차</strong> (makcha, last train) and <strong>첫차</strong> '
                          '(cheotcha, first train). The trap is that the last train of the night often does not run the whole line — '
                          'a 23:56 train can be marked “DMC행”, meaning it terminates at Digital Media City, before your stop. '
                          'Check the destination, not just the time.',
         'zh': '两个词最有用：<strong>막차</strong>（末班车）和 <strong>첫차</strong>（首班车）。陷阱在于：当晚最后一班常常不跑完整条线 —— '
               '23:56 的那班可能标着“DMC행”，意思是终点到数码媒体城，还没到你那一站。看时间，也要看终点。'},
        {'t': 'p', 'en': 'Kakao Map and Naver Map both show per-station first and last trains if you open the station page; the '
                          'subway apps do the same. Google Maps is unreliable for Seoul transit times — do not plan a tight '
                          'connection on it.',
         'zh': 'Kakao Map 与 Naver Map 打开车站页面后都能看到分方向的首次班车时间，地铁 App 也一样。'
               'Google 地图在首尔的公共交通时间并不可靠 —— 不要用它安排紧张的换乘。'},
        {'t': 'h2', 'en': 'If you miss it: four ways home', 'zh': '错过了：四种回家方式'},
        {'t': 'steps',
         'en': ['<strong>Owl bus.</strong> Routes are numbered N13–N75 and cross the city end to end. ₩2,500 flat with a card, '
                'about every 10–40 minutes depending on the route. Transfers count for 60 minutes between 21:00 and 07:00.',
                '<strong>Taxi.</strong> Base ₩4,800, then 131 m per ₩100. Between 23:00 and 02:00 the meter adds 40%, so a '
                '₩15,000 daytime ride becomes ₩21,000. Kakao T needs a Kakao account; the taxi rank at Seoul Station or '
                'Gangnam Station is the fallback, and drivers take cards.',
                '<strong>Late AREX plus a taxi.</strong> If you are coming from the airport after 23:40, the trains still '
                'reach Digital Media City until about 00:30 — a taxi from there into the centre is much cheaper than from Incheon.',
                '<strong>Stay out.</strong> Convenience stores, 24-hour cafés and jjimjilbang saunas (₩15,000–20,000) are open; '
                'the first train is only a few hours away.'],
         'zh': ['<strong>深夜巴士。</strong>线路编号 N13–N75，横穿全城。刷卡一口价 2,500 韩元，视线路每 10–40 分钟一班。'
                '21:00 至次日 07:00 之间换乘按 60 分钟计算。',
                '<strong>出租车。</strong>起步 4,800 韩元，之后每 131 米 100 韩元。23:00 至 02:00 加价 40%，'
                '白天 1.5 万韩元的路程会变成 2.1 万。Kakao T 需要 Kakao 账号；备选是首尔站或江南站的出租车候车点，司机都收卡。',
                '<strong>机场铁路 + 出租车。</strong>23:40 之后从机场出发，列车仍会到数码媒体城（约到 00:30）—— '
                '从那里打车进城比从仁川打车便宜得多。',
                '<strong>先别回家。</strong>便利店、24 小时咖啡店、汗蒸房（1.5–2 万韩元）都开着，首班车只剩几个小时。']},
        {'t': 'h2', 'en': 'The owl buses worth knowing', 'zh': '值得记住的深夜巴士'},
        {'t': 'facts', 'rows': [
            ('N15', 'N15', 'Uidong ↔ Sadang, 23:30–03:30, every 15–30 min — the north–south line through the centre', '牛耳洞 ↔ 舍堂，23:30–03:30，15–30 分钟一班 —— 贯穿市中心的南北线'),
            ('N26', 'N26', 'Banghwa ↔ Sinnae, 00:00–03:25, every 20–25 min — west to east across the river', '傍花 ↔ 新内，00:00–03:25，20–25 分钟一班 —— 跨江东西向'),
            ('N61', 'N61', 'Sinjeong ↔ Sanggye, 23:40–04:10, every 10–30 min — the most frequent route, via Gangnam', '新亭 ↔ 上溪，23:40–04:10，10–30 分钟一班 —— 班次最密，经江南'),
            ('N62', 'N62', 'Sinjeong ↔ Myeonmok, 23:40–03:10, every 15–20 min', '新亭 ↔ 面牧，23:40–03:10，15–20 分钟一班'),
        ]},
        {'t': 'callout',
         'en': 'Times above are departures from the route’s starting point, so your stop is later. The last bus leaves the '
               'start at 03:10–04:10 depending on the route — after that it is taxis until 05:30.',
         'zh': '上表是各线路起点发车时间，你所在站点会更晚。末班车按线路不同在 03:10–04:10 从起点发出 —— 之后再想走就只有出租车，直到 5:30。'},
        {'t': 'h2', 'en': 'Late flights into Incheon', 'zh': '深夜抵达仁川的航班'},
        {'t': 'p', 'en': 'If you land after 23:40 the airport train is gone. The night limousine buses (N6000-series and '
                          'N6701/N6703) run to Seoul Station, Jongno and Gangnam for ₩18,000, and the taxi rank outside '
                          'arrivals runs all night — budget ₩70,000–80,000 to the city centre including the night surcharge '
                          'and the toll.',
         'zh': '23:40 之后落地，机场铁路已经停了。夜间机场大巴（N6000 系列与 N6701/N6703）开往首尔站、钟路、江南，票价 18,000 韩元；'
               '到达层外的出租车候车点通宵运营 —— 到市中心含夜间加价和过路费预算 7–8 万韩元。'},
        {'t': 'p', 'en': 'The 4K map marks the stations where the night buses stop, so you can plan the walk home before you '
                          'go out. Download it in the tool card below, or open the saved Google map.',
         'zh': '4K 地图上标了深夜巴士的停靠站，出门前就能想好下车后怎么走。可以在下面的工具卡里下载，或打开收藏的谷歌地图。'},
        {'t': 'picks', 'en': 'Get there and back', 'zh': '往返交通',
         'items': ['AREX Incheon Airport Express Voucher',
                   'Incheon Airport Limousine Bus Ticket',
                   'T-money Card, Ready at Incheon Airport',
                   '5G eSIM South Korea | SKT',
                   'Seoul Night Sightseeing Bus']},
    ],
    related=[('/map/', 'The Seoul Pocket Map', '首尔口袋地图'), ('/tickets/', 'Tickets & tours', '门票与一日游'),
             ('/guides/airport-exchange/', 'Airport money', '机场换钱')],
)

GUIDES = [TAX_REFUND, AIRPORT_MONEY, PALACE_HOURS, LAST_TRAIN]

# ── Itinerary ──────────────────────────────────────────────────────────────
ITINERARY = dict(
    blurb_en='Day 1 old city, Day 2 Gangnam and the river, Day 3 Hongdae and Seongsu — timed to the palace closures.',
    blurb_zh='第 1 天老城、第 2 天江南与汉江、第 3 天弘大与圣水 —— 按宫殿休日排好。',
    slug='3-days',
    title='Three days in Seoul — an hour-by-hour plan with the bookings | Seoul in Pocket',
    desc='A three-day Seoul itinerary that works with palace closing days: the old city on day one, Gangnam and '
         'the river on day two, Hongdae and Seongsu on day three — with the ticket and booking for every stop.',
    badge_en='Itinerary · 3 days', badge_zh='行程 · 三天',
    h1_en='Three days, <em>no wasted mornings</em>.',
    h1_zh='三天，<em>一个上午都不浪费</em>。',
    lede_en='A first-trip order that respects the things that break plans:\n'
            'Monday and Tuesday palace closures,\n'
            'the 10:00 guard ceremony,\n'
            'sunset at 17:15 in December,\n'
            'and the last train.\n'
            'Each stop that needs a ticket has the booking next to it.',
    lede_zh='这套顺序专为容易打乱计划的事而排：\n'
            '周一与周二的宫殿休日、\n'
            '10:00 的换岗仪式、\n'
            '12 月 17:15 左右的日落、\n'
            '以及末班车。\n'
            '每个需要门票的停留点旁边都放了预订卡片。',
    meta_en='Built for winter 2026 · palace hours checked against the Royal Palaces and Tombs Center · walking times from the metro exit',
    meta_zh='按 2026 年冬季编排 · 宫殿时间依据宫陵遗址本部 · 步行时间从地铁出口算起',
    days=[
        dict(
            label_en='Day 1', label_zh='第 1 天',
            title_en='The old city: palace, hanbok, tea', title_zh='老城：宫殿、韩服、茶',
            sub_en='Jongno–Myeongdong · 08:30–21:30 · Line 3 to Gyeongbokgung, then everything on foot',
            sub_zh='钟路–明洞 · 08:30–21:30 · 3 号线到景福宫，之后全程步行',
            note_en='Works Wednesday to Sunday.\n'
                    'Gyeongbokgung is closed on Tuesdays and Changdeokgung on Mondays.\n'
                    'If your day one is a Monday, run Day 2 and come back on Wednesday.',
            note_zh='适合周三到周日。\n景福宫周二休、昌德宫周一休。\n如果你第一天是周一，就先走第 2 天，周三再回来。',
            stops=[
                ('08:30', 'Hanbok rental by Gyeongbokgung',
                 'Pick up hanbok at a shop near exit 4.\nHair styling takes 20 minutes, and the gate is free in hanbok.',
                 '景福宫旁租韩服', '在 4 号出口附近的店取韩服。\n做发型约 20 分钟，穿韩服进宫免门票。'),
                ('09:00', 'Gyeongbokgung',
                 'Geunjeongjeon, Gyeonghoeru and the pond before the crowds.\nEntry until 16:00 in winter.',
                 '景福宫', '人少时先看勤政殿、庆会楼与池塘。\n冬季 16:00 停止入场。'),
                ('10:00', 'Royal guard changing at Gwanghwamun',
                 'Twenty minutes, free, twice a day (10:00 and 14:00).\nNever on Tuesdays.',
                 '光化门换岗仪式', '20 分钟，免费，每天两场（10:00、14:00）。\n周二不举行。'),
                ('11:30', 'Bukchon Hanok Village',
                 'Uphill lanes of 100-year-old houses.\nKeep your voice down — people live here.',
                 '北村韩屋村', '百年老屋的上坡小巷。\n请小声，这里仍有人住。'),
                ('12:30', 'Lunch: samgyetang at Tosokchon',
                 'Ginseng chicken soup, ₩20,000-ish.\nThe queue moves fast.',
                 '午餐：土俗村参鸡汤', '人参鸡汤，约 2 万韩元。\n队伍走得很快。'),
                ('14:00', 'Changdeokgung + Secret Garden',
                 'English garden tour at 14:30 in December.\nBook six days ahead.',
                 '昌德宫 + 后苑', '12 月英语后苑导览 14:30。\n提前六天预约。'),
                ('16:30', 'Tea in a hanok: Korea House Kohojae',
                 'One pot of tea in a hanok room, no rush.\nLast entry around 18:00.',
                 '韩屋茶：Korea House Kohojae', '在韩屋里喝一壶茶，不赶时间。\n最后入场约 18:00。'),
                ('18:00', 'Cheonggyecheon stream walk',
                 'Lit after dark.\nTwenty minutes to Myeongdong.',
                 '清溪川散步', '天黑后亮灯。\n走 20 分钟到明洞。'),
                ('19:00', 'Dinner: Korean fried chicken',
                 'BHC or Puradak deliver to hotels.\nEat in Myeongdong if you want the noise.',
                 '晚餐：韩式炸鸡', 'BHC 或 Puradak 可送到酒店。\n想热闹就在明洞吃。'),
                ('21:00', 'Deoksugung night walk',
                 'Open until 21:00 all year.\nThe only palace you can see after dinner.',
                 '德寿宫夜游', '全年开到 21:00。\n唯一能在晚饭后进的宫殿。'),
            ],
            picks_en='Book for Day 1', picks_zh='第 1 天预订',
            items=['Gyeongbokgung Palace Admission',
                   'Hanbok Rental with Korean Hairstyling at Hanboknam Gyeongbokgung',
                   'Tosokchon Samgyetang',
                   'Korea House Kohojae Tea',
                   'BHC Chicken Delivery (for foreigners)',
                   'Gyeongbokgung Guard Ceremony Half-Day Tour'],
        ),
        dict(
            label_en='Day 2', label_zh='第 2 天',
            title_en='Gangnam, the river and the skyline', title_zh='江南、汉江与天际线',
            sub_en='Gangnam · 09:30–22:00 · Line 2 to Samseong, Line 2/8 to Jamsil',
            sub_zh='江南 · 09:30–22:00 · 2 号线到三成，2/8 号线到蚕室',
            note_en='Every stop on this day is indoors or covered.\n'
                    'That makes it the right day for rain or a hangover.',
            note_zh='这一天几乎都在室内或有遮挡。\n下雨或宿醉的日子就排它。',
            stops=[
                ('09:30', 'K-pop dance class in Gangnam',
                 'A class with a video at the end.\nNo experience needed, and the teachers work in English.',
                 '江南 K-pop 舞蹈课', '下课后会拿到视频。\n零基础可上，老师用英语带课。'),
                ('12:00', 'Lunch around Samseong',
                 'Department-store basements are the safest bet for a group with different tastes.',
                 '三成一带午餐', '口味不一时，百货地下美食层最稳妥。'),
                ('14:00', 'COEX Aquarium',
                 'Two hours underground.\nGood for a cold or rainy afternoon.',
                 'COEX 水族馆', '地下两小时。\n冷天雨天的好选择。'),
                ('16:00', 'Starfield Library & Bongeunsa',
                 'The library for the photo.\nThe temple across the road for the quiet.',
                 '星空图书馆与奉恩寺', '图书馆拍照。\n马路对面的寺庙安静。'),
                ('17:30', 'Seoul Sky, Lotte World Tower',
                 'Sunset in December is about 17:15.\nGo up at 16:40 to catch both light and night.',
                 '乐天世界塔 Seoul Sky', '12 月日落约 17:15。\n16:40 上去，白天和夜景都能看到。'),
                ('19:30', 'Dinner in Jamsil',
                 'Then walk Seokchon Lake.\nTen minutes from the tower.',
                 '蚕室晚餐', '饭后绕石村湖走一圈。\n离塔十分钟。'),
                ('21:00', 'Han River park',
                 'Convenience-store ramen by the water is a Seoul ritual,\nnot a compromise.',
                 '汉江公园', '在江边吃便利店拉面是首尔仪式，\n不是将就。'),
            ],
            picks_en='Book for Day 2', picks_zh='第 2 天预订',
            items=['Kpop Dance Class in Gangnam (incl. Video)',
                   'SEA LIFE COEX Aquarium',
                   'Seoul Sky Lotte World Tower Ticket',
                   'Seoul Yeouido Eland Hangang River Cruise'],
        ),
        dict(
            label_en='Day 3', label_zh='第 3 天',
            title_en='Hongdae, Seongsu, and a show', title_zh='弘大、圣水，加一场演出',
            sub_en='Hongdae–Seongsu–Dongdaemun · 10:00–22:30 · Line 2 to Hongdae, Line 2 to Seongsu',
            sub_zh='弘大–圣水–东大门 · 10:00–22:30 · 2 号线到弘大，2 号线到圣水',
            note_en='Leave the last afternoon light for Seongsu’s brick alleys.\n'
                    'The cafés there close around 21:00.',
            note_zh='把下午最后的光留给圣水的红砖小巷。\n那里的咖啡店大约 21:00 关门。',
            stops=[
                ('10:00', 'Hair or personal colour in Hongdae',
                 'About two hours, appointment only.\nEnglish-speaking desks on most streets.',
                 '弘大做头发或个人色彩', '大约两小时，需预约。\n多数店有英语服务台。'),
                ('12:30', 'Brunch in Yeonnam-dong',
                 'The alley behind Hongdae station,\nwhere the queues are for a reason.',
                 '延南洞早午餐', '弘大站后的小巷，\n排队的店都有理由。'),
                ('14:00', 'Seongsu: perfume class',
                 'Make a 30 ml bottle, take it home.\n90 minutes.',
                 '圣水：调香课', '调一瓶 30 毫升香水带走。\n90 分钟。'),
                ('16:00', 'Seongsu cafés and brick alleys',
                 'WHIPPED HOUSE for the cake.\nThen walk the old shoe-factory streets.',
                 '圣水咖啡与红砖巷', 'WHIPPED HOUSE 吃蛋糕。\n再逛旧鞋厂街区。'),
                ('17:30', 'Dongdaemun or more shopping',
                 'The Yellow Balloon city bus loops the design district.\nTake it if your feet are done.',
                 '东大门或继续购物', '走不动了，就坐黄色气球城市巴士绕设计区一圈。'),
                ('19:30', 'Nanta or The Painters',
                 'Non-verbal, so no language problem.\nBook the 20:00 slot.',
                 '乱打秀或 The Painters', '无台词，没有语言问题。\n订 20:00 场。'),
                ('21:30', 'Last chicken and beer',
                 'Then check the last train.\nSee the guide below.',
                 '最后一顿炸鸡啤酒', '然后看末班车。\n见下方攻略。'),
            ],
            picks_en='Book for Day 3', picks_zh='第 3 天预订',
            items=['Color of You Hongdae',
                   '.NOTE Seongsu Perfume Class',
                   'WHIPPED HOUSE Seongsu',
                   'Dongdaemun Yellow Balloon City Bus',
                   'Nanta Show Ticket in Seoul',
                   'THE PAINTERS Live Art K-pop Dance Show in Seoul'],
        ),
    ],
    stay_en='Where to sleep', stay_zh='住哪里',
    stay_note_en='A base between Jongno and Myeongdong puts Day 1 on foot.\n'
                 'Hanok stays in Bukchon are atmospheric and quiet after 22:00.\n'
                 'Gangnam hotels suit Day 2 better, but add 30 minutes to every palace morning.',
    stay_note_zh='住在钟路到明洞之间，第 1 天可以全程步行。\n'
                 '北村韩屋氛围好，22:00 后很安静。\n'
                 '江南的酒店更适合第 2 天，但每个去宫殿的早晨都要多花 30 分钟。',
    stay_items=['Four Seasons Hotel Seoul', 'The Westin Chosun Seoul', 'Bukchon Sohyeondang Hanok Stay',
                'Bukchon Yeonwoo Hanok Stay'],
    related=[('/guides/palace-hours/', 'Palace hours & closing days', '宫殿时间与休日'),
             ('/guides/last-train/', 'Last train & night buses', '末班车与夜间巴士'),
             ('/guides/tax-refund/', 'Tax refund', '退税')],
)
