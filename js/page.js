/* Service pages: menu, header shadow, WhatsApp links. Analytics is in js/analytics.js. */
(function () {
  'use strict';
  var WHATSAPP = '918867827244'; // main WhatsApp (Karthik). Country code + number, no "+" or spaces.

  var nav = document.querySelector('.nav');
  var onScroll = function () { nav.classList.toggle('scrolled', window.scrollY > 30); };
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  var burger = document.querySelector('.burger');
  var links = document.querySelector('.nav-links');
  burger.addEventListener('click', function () {
    var open = burger.getAttribute('aria-expanded') !== 'true';
    burger.setAttribute('aria-expanded', open);
    links.classList.toggle('open', open);
  });

  document.querySelectorAll('[data-wa]').forEach(function (el) {
    el.href = 'https://wa.me/' + (el.getAttribute('data-wa-to') || WHATSAPP) + '?text=' + encodeURIComponent(el.getAttribute('data-wa'));
    el.target = '_blank';
    el.rel = 'noopener';
  });

  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
