/* Event tracking for every page of sahyoraworks.com.
   The Google tag itself (G-H5VX80HPK3) is pasted at the top of each page's <head>,
   as Google asks, so its checker can find it. This file only sends events to it.
   Never send names, phone numbers or messages to Google. */
(function () {
  'use strict';
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  // Count the live site only, so local previews don't show up as visitors.
  var on = /^(www\.)?sahyoraworks\.com$/.test(location.hostname);
  if (!on) window['ga-disable-G-H5VX80HPK3'] = true;

  // Which kind of page, and which service, each event came from
  function serviceSlug(path) {
    var m = /\/services\/([a-z0-9-]+)\//.exec(path);
    return m ? m[1] : '';
  }
  var pageService = serviceSlug(location.pathname);
  var pageType = pageService ? 'service' : /\/services\/(index\.html)?$/.test(location.pathname) ? 'services_list' : 'home';

  function track(name, params) {
    if (!on) return;
    var data = { page_type: document.body && document.body.getAttribute('data-page') === '404' ? 'not_found' : pageType };
    if (pageService && data.page_type !== 'not_found') data.service_page = pageService;
    for (var key in params) data[key] = params[key];
    try { window.gtag('event', name, data); } catch (e) { /* ignore */ }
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
    } else if (a.host === location.host && serviceSlug(a.pathname)) {
      track('service_page_click', { link_location: loc, link_service: serviceSlug(a.pathname) });
    }
  });

  // First time someone starts filling in the enquiry form (compare with generate_lead to see drop-off)
  var formStarted = false;
  document.addEventListener('focusin', function (e) {
    if (formStarted || !e.target.closest || !e.target.closest('#enquiryForm')) return;
    formStarted = true;
    track('enquiry_form_start', { form: 'enquiry' });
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
