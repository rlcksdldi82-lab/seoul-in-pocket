/* Seoul in Pocket — GA4 measurement (G-K6P960G6BL), one file for every page.
 *
 * Loaded by index.html and by the pages build_pages.py generates (categories, map,
 * guides, itinerary), so a card click is counted the same way wherever it happens.
 * Nothing is sent when the tag never loaded or this browser opted out (/?gaoff=1);
 * index.html sets window.sipGaOff in that case, and ?debug=1 pages stay out of GA too.
 *
 * Events
 *   affiliate_click  partner · spot_name · link_url · destination_host (+ campaign)
 *   category_click   category · label · link_url
 *   map_download     download_type (map_4k | google_map) · file_lang · file_name · link_url
 *   newsletter_signup (sent from index.html's own submit) · method · form
 *   google_map_open  (kept for the reports that already read it)
 *
 * Campaign: the utm_* parameters a visitor arrives with (Instagram profile or a single
 * post) are read once, kept in sessionStorage for the visit, and attached to every
 * event as campaign_source / campaign_medium / campaign_name / campaign_content. Internal
 * links stay clean — GA4 keeps the session's campaign — so a visitor who lands on
 * /guides/tax-refund/ from a reel and then opens /tickets/ is still one campaign session.
 */
(function () {
  'use strict';
  if (window.sipTrack) return;

  var CAMPAIGN_KEY = 'sip_campaign';

  function readUtm(search) {
    var out = {};
    ['source', 'medium', 'campaign', 'content', 'term'].forEach(function (k) {
      var m = new RegExp('[?&]utm_' + k + '=([^&#]*)').exec(search);
      if (m) {
        try { out[k] = decodeURIComponent(m[1].replace(/\+/g, ' ')); }
        catch (e) { out[k] = m[1]; }
      }
    });
    return out;
  }

  var campaign = (function () {
    var here = readUtm(location.search || '');
    try {
      if (here.source || here.medium || here.campaign) {
        var fresh = {
          source: here.source || '',
          medium: here.medium || '',
          campaign: here.campaign || '',
          content: here.content || '',
          term: here.term || '',
          landing: location.pathname + (location.search || '')
        };
        sessionStorage.setItem(CAMPAIGN_KEY, JSON.stringify(fresh));
        return fresh;
      }
      return JSON.parse(sessionStorage.getItem(CAMPAIGN_KEY) || '{}') || {};
    } catch (e) {
      return here;
    }
  })();

  function sipTrack(eventName, params) {
    if (window.sipGaOff) return;
    if (typeof window.gtag !== 'function') return;
    var p = {};
    if (params) { for (var k in params) { if (Object.prototype.hasOwnProperty.call(params, k)) p[k] = params[k]; } }
    if (campaign && campaign.source && !p.campaign_source) {
      p.campaign_source = campaign.source;
      p.campaign_medium = campaign.medium || '(not set)';
      p.campaign_name = campaign.campaign || '(not set)';
      if (campaign.content) p.campaign_content = campaign.content;
    }
    p.page_language = document.documentElement.getAttribute('data-lang') === 'zh' ? 'zh' : 'en';
    try { window.gtag('event', eventName, p); } catch (e) {}
  }
  window.sipTrack = sipTrack;
  window.sipCampaign = campaign;

  function sipHostOf(url) {
    if (!url) return '';
    try { return new URL(url, location.href).hostname.toLowerCase(); } catch (e) { return ''; }
  }

  // 'creatrip' | 'klook' | 'trip' | ''
  function sipPartnerFromUrl(url) {
    var host = sipHostOf(url);
    if (!host) return '';
    if (host === 'creatrip.com' || /\.creatrip\.com$/.test(host)) return 'creatrip';
    if (host === 'klook.com' || /\.klook\.com$/.test(host)) return 'klook';
    if (host === 'trip.com' || /\.trip\.com$/.test(host)) return 'trip';
    return '';
  }

  // The product name of the card that was clicked, always the English label so a
  // report keeps one name per spot whatever language the visitor was reading.
  function sipSpotName(el) {
    try {
      var card = el.closest('.spot-card');
      if (card) {
        var t = card.querySelector('.spot-title');
        if (t) return (t.getAttribute('data-en') || t.textContent || '').trim();
      }
      var hub = el.closest('.hub-spot-item');
      if (hub) {
        var ht = hub.querySelector('.hub-spot-title');
        if (ht) return (ht.getAttribute('data-en') || ht.textContent || '').trim();
      }
    } catch (e) {}
    return '';
  }

  // The partner URL a legacy button hands to openBookingModal('name', 'url', 'benefit').
  function sipUrlFromOnclick(el) {
    var attr = el && el.getAttribute ? el.getAttribute('onclick') : '';
    if (!attr) return '';
    var m = attr.match(/openBookingModal\(\s*'((?:[^'\\]|\\.)*)'\s*,\s*'((?:[^'\\]|\\.)*)'/);
    return m ? m[2] : '';
  }

  // The saved Google map, opened from the tools card or the map page.
  window.trackGoogleMapOpen = function (el) {
    var url = (el && el.href) || 'https://www.google.com/maps/d/view?mid=1W3JnpUntWlXX0SJvivt2pc-sXQGxFTE';
    sipTrack('map_download', { download_type: 'google_map', file_lang: 'all', link_url: url });
    sipTrack('google_map_open', { link_url: url });
  };

  document.addEventListener('click', function (e) {
    if (window.sipGaOff || typeof window.gtag !== 'function') return;
    var node = e.target && e.target.closest ? e.target : null;
    if (!node) return;

    // The 4K map downloads (EN / 中文): the anchor carries the file and a download name.
    var map = node.closest('a[href*="seoul_kawaii_map_"]');
    if (map) {
      var file = map.getAttribute('href') || '';
      sipTrack('map_download', {
        download_type: 'map_4k',
        file_lang: file.indexOf('_zh') !== -1 ? 'zh' : 'en',
        file_name: map.getAttribute('download') || '',
        link_url: map.href || file
      });
    }

    // Category chips: /beauty, /kpop, /food, /stays, /tickets, /deals, /map, /guides…
    var chip = node.closest('a.chip');
    if (chip) {
      sipTrack('category_click', {
        category: chip.getAttribute('data-chip') || '',
        label: (chip.getAttribute('data-en') || chip.textContent || '').trim(),
        link_url: chip.href || ''
      });
    }

    // A partner click: a whole product card, a card CTA, or any plain link to one of them.
    var url = '';
    var link = node.closest('a[href]');
    if (link && !node.closest('#bookingModal')) {
      var href = link.getAttribute('href') || '';
      if (sipPartnerFromUrl(href)) url = link.href || href;
    }
    if (!url) {
      var cardBtn = node.closest('.btn-book, .hub-spot-item, [onclick*="openBookingModal"]');
      if (cardBtn) {
        var candidate = sipUrlFromOnclick(cardBtn);
        if (sipPartnerFromUrl(candidate)) url = candidate;
      }
    }
    if (!url) return;

    sipTrack('affiliate_click', {
      partner: sipPartnerFromUrl(url),
      spot_name: sipSpotName(node) || '(not set)',
      destination_host: sipHostOf(url),
      link_url: url
    });
  }, true);
})();
