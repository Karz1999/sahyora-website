/* Google Analytics 4 for every page of sahyoraworks.com.
   Put your Measurement ID below (GA4 → Admin → Data streams → Web → Measurement ID).
   Never send names, phone numbers or messages to Google. */
(function () {
  'use strict';
  var GA_ID = 'G-XXXXXXXXXX';

  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  var on = /^G-[A-Z0-9]+$/.test(GA_ID) && GA_ID !== 'G-XXXXXXXXXX';
  if (on) {
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    document.head.appendChild(s);
    window.gtag('js', new Date());
    window.gtag('config', GA_ID);
  }

  function track(name, params) {
    if (!on) return;
    try { window.gtag('event', name, params || {}); } catch (e) { /* ignore */ }
  }
  function where(el) {
    if (el.closest('.nav')) return 'header';
    if (el.closest('.footer')) return 'footer';
    if (el.closest('.fab')) return 'floating_button';
    if (el.closest('#drawer')) return 'enquiry_drawer';
    var sec = el.closest('section[id]');
    return sec ? sec.id : 'other';
  }
  window.sahyoraTrack = track;
  window.sahyoraWhere = where;

  // WhatsApp, phone, email, map, social and service-page link clicks
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || a.hasAttribute('data-send-list')) return;
    var href = a.getAttribute('href') || '';
    var loc = where(a);
    if (a.hasAttribute('data-wa') || href.indexOf('wa.me/') > -1) {
      track('whatsapp_click', { link_location: loc, contact_person: a.getAttribute('data-wa-to') || 'main' });
    } else if (href.indexOf('tel:') === 0) {
      track('click_to_call', { link_location: loc, phone_number_id: href.slice(-4) });
    } else if (href.indexOf('mailto:') === 0) {
      track('email_click', { link_location: loc });
    } else if (href.indexOf('google.com/maps') > -1) {
      track('directions_click', { link_location: loc });
    } else if (/instagram\.com|linkedin\.com/.test(href)) {
      track('social_click', { link_location: loc, platform: href.indexOf('instagram') > -1 ? 'instagram' : 'linkedin' });
    }
  });

  // FAQ questions and civil cards opened ("toggle" does not bubble, so listen in the capture phase)
  document.addEventListener('toggle', function (e) {
    var d = e.target;
    if (!d || d.tagName !== 'DETAILS' || !d.open) return;
    var label = d.querySelector('summary');
    var text = label ? label.textContent.trim().slice(0, 100) : '';
    if (d.closest('.faq')) track('faq_open', { question: text });
    else if (d.classList.contains('cv')) track('civil_card_open', { card: text });
  }, true);

  document.addEventListener('DOMContentLoaded', function () {
    if (document.body.getAttribute('data-page') === '404') track('page_not_found', { page_path: location.pathname });

    // Which sections people reach: shows where visitors stop scrolling and leave
    if (!('IntersectionObserver' in window)) return;
    var seen = {};
    var count = 0;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        var id = en.target.id;
        if (!en.isIntersecting || seen[id]) return;
        seen[id] = true;
        count += 1;
        io.unobserve(en.target);
        track('section_view', { section_id: id, section_order: count });
      });
    }, { rootMargin: '0px 0px -50% 0px' });
    document.querySelectorAll('main section[id]').forEach(function (sec) { io.observe(sec); });
  });
})();
