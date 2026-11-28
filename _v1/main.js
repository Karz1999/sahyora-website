/* Sahyora Digital & Construction — interactions (anime.js v3) */
(function () {
  'use strict';

  // ======= EDIT THESE =======
  const CONFIG = {
    whatsapp: '910000000000', // country code + number, no "+" or spaces
  };
  // ==========================

  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const A = window.anime;

  // If anime.js failed to load or the visitor prefers less motion,
  // show everything immediately instead of leaving it hidden.
  if (!A || reduced) document.documentElement.classList.remove('js');
  const animate = !!A && !reduced;

  const waLink = (text) => `https://wa.me/${CONFIG.whatsapp}?text=${encodeURIComponent(text)}`;
  $$('[data-year]').forEach((el) => (el.textContent = new Date().getFullYear()));

  /* ---------- header ---------- */
  const nav = $('.nav');
  const onScroll = () => nav.classList.toggle('scrolled', window.scrollY > 30);
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  const burger = $('.burger');
  const links = $('.nav-links');
  burger.addEventListener('click', () => {
    const open = burger.getAttribute('aria-expanded') !== 'true';
    burger.setAttribute('aria-expanded', open);
    links.classList.toggle('open', open);
  });
  $$('a', links).forEach((a) => a.addEventListener('click', () => {
    burger.setAttribute('aria-expanded', 'false');
    links.classList.remove('open');
  }));

  /* ---------- WhatsApp links ---------- */
  $$('[data-wa]').forEach((el) => {
    el.href = waLink(el.dataset.wa);
    el.target = '_blank';
    el.rel = 'noopener';
  });

  /* ---------- line drawing helper ---------- */
  function prepDraw(svg) {
    const paths = $$('.ln', svg);
    paths.forEach((p) => {
      const len = p.getTotalLength ? p.getTotalLength() : 0;
      p.style.strokeDasharray = len;
      p.style.strokeDashoffset = len;
    });
    $$('text', svg).forEach((t) => (t.style.opacity = 0));
    return paths;
  }
  function draw(svg, opts = {}) {
    if (!animate) return;
    const paths = $$('.ln', svg);
    const tl = A.timeline({ easing: 'easeInOutCubic' });
    tl.add({
      targets: paths,
      strokeDashoffset: [A.setDashoffset, 0],
      duration: opts.duration || 1400,
      delay: A.stagger(opts.stagger || 90),
    }).add({ targets: $$('text', svg), opacity: [0, 1], duration: 500 }, '-=400');
    return tl;
  }
  if (animate) $$('.draw-svg').forEach(prepDraw);

  /* ---------- hero intro ---------- */
  const lines = $$('.hero-title .line');
  lines.forEach((l) => (l.innerHTML = `<span>${l.innerHTML}</span>`));

  if (animate) {
    const ems = $$('.hero-title em');
    ems.forEach((e) => e.style.setProperty('--u', 0));
    const tl = A.timeline({ easing: 'easeOutExpo' });
    tl.add({ targets: '.hero .sheet-tag, .eyebrow', opacity: [0, 1], translateY: [-12, 0], duration: 700, delay: A.stagger(120) })
      .add({ targets: '.hero-title .line > span', translateY: ['105%', '0%'], duration: 1100, delay: A.stagger(110) }, '-=500')
      .add({ targets: { u: 0 }, u: 1, duration: 800, easing: 'easeInOutQuart', update: (a) => ems.forEach((e) => e.style.setProperty('--u', a.animatables[0].target.u)) }, '-=500')
      .add({ targets: '.hero-sub, .kn, .hero-cta .btn', opacity: [0, 1], translateY: [24, 0], duration: 800, delay: A.stagger(90) }, '-=900')
      .add({ targets: '.hero-stats li', opacity: [0, 1], translateY: [20, 0], duration: 700, delay: A.stagger(80) }, '-=600');
    draw($('#heroSvg'), { duration: 1800, stagger: 110 });

    // gentle parallax float on the hero drawing
    A({ targets: '#heroSvg', translateY: [-6, 6], direction: 'alternate', loop: true, duration: 3800, easing: 'easeInOutSine' });
  }

  /* ---------- count-up stats ---------- */
  function countUp(el) {
    const end = +el.dataset.countup;
    const suffix = el.dataset.suffix || '';
    if (!animate) { el.textContent = end + suffix; return; }
    const o = { v: 0 };
    A({ targets: o, v: end, round: 1, duration: 1600, easing: 'easeOutExpo', update: () => (el.textContent = o.v + suffix) });
  }

  /* ---------- scroll reveal ---------- */
  const io = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      const el = entry.target;
      io.unobserve(el);
      reveal(el);
    });
  }, { threshold: 0.08, rootMargin: '0px 0px -8% 0px' });

  function reveal(el) {
    if (el.matches('[data-countup]')) return countUp(el);
    if (!animate) return;

    if (el.matches('[data-division]')) {
      const art = $('.division-art', el);
      const flip = el.classList.contains('flip');
      const tl = A.timeline({ easing: 'easeOutExpo' });
      // the drawing panel pops in like a card being slapped on the table
      tl.add({ targets: art, opacity: [0, 1], scale: [0.82, 1], rotate: [flip ? 4 : -4, 0], translateY: [60, 0], duration: 1000 })
        .add({ targets: $$('.division-body > :not(.chips)', el), opacity: [0, 1], translateX: [flip ? -40 : 40, 0], duration: 800, delay: A.stagger(90) }, '-=700')
        // the service chips pop up one after another, elastic
        .add({
          targets: $$('.chips li', el),
          opacity: [0, 1],
          scale: [0.3, 1],
          translateY: [30, 0],
          rotate: () => [A.random(-14, 14), 0],
          duration: 900,
          easing: 'easeOutElastic(1, .6)',
          delay: A.stagger(55, { from: 'first' }),
        }, '-=600');
      draw($('svg', art), { duration: 1300, stagger: 80 });
      return;
    }
    if (el.matches('.fleet-grid')) {
      A({ targets: $$('.machine', el), opacity: [0, 1], translateY: [80, 0], rotateX: [-35, 0], duration: 1100, delay: A.stagger(80, { grid: [4, 2], from: 'first' }), easing: 'easeOutExpo' });
      return;
    }
    if (el.matches('.steps')) {
      A.timeline({ easing: 'easeOutExpo' })
        .add({ targets: '.steps-line .ln', strokeDashoffset: [A.setDashoffset, 0], duration: 1400, easing: 'easeInOutQuart' })
        .add({ targets: $$('[data-step]', el), opacity: [0, 1], translateY: [50, 0], duration: 900, delay: A.stagger(150) }, 0)
        .add({ targets: $$('.step-no', el), scale: [0, 1], rotate: [-180, 0], duration: 900, delay: A.stagger(150), easing: 'easeOutBack' }, 200);
      return;
    }
    if (el.matches('.about-media')) {
      A({ targets: '.p1', opacity: [0, 1], translateX: [-80, 0], rotate: [-14, -4], duration: 1200, easing: 'easeOutExpo' });
      A({ targets: '.p2', opacity: [0, 1], translateX: [80, 0], rotate: [16, 5], duration: 1200, delay: 180, easing: 'easeOutExpo' });
      return;
    }
    if (el.matches('.section-head')) {
      A({ targets: el.children, opacity: [0, 1], translateY: [40, 0], duration: 900, delay: A.stagger(100), easing: 'easeOutExpo' });
    }
  }

  $$('[data-countup], [data-division], .fleet-grid, .steps, .about-media, .section-head').forEach((el) => io.observe(el));
  if (animate) $$('.division-art').forEach((a) => (a.style.opacity = 0));

  /* ---------- 3D tilt on machine cards ---------- */
  if (animate && window.matchMedia('(hover: hover)').matches) {
    $$('[data-tilt]').forEach((card) => {
      card.addEventListener('mousemove', (e) => {
        const r = card.getBoundingClientRect();
        const x = (e.clientX - r.left) / r.width - 0.5;
        const y = (e.clientY - r.top) / r.height - 0.5;
        A.remove(card);
        A({ targets: card, rotateY: x * 14, rotateX: -y * 14, duration: 300, easing: 'easeOutQuad' });
      });
      card.addEventListener('mouseleave', () => {
        A.remove(card);
        A({ targets: card, rotateY: 0, rotateX: 0, duration: 900, easing: 'easeOutElastic(1, .5)' });
      });
    });
  }

  /* ---------- enquiry basket ---------- */
  const STORE_KEY = 'sahyora-enquiry';
  let picked = [];
  try { picked = JSON.parse(localStorage.getItem(STORE_KEY)) || []; } catch (e) { picked = []; }

  const countEl = $('[data-count]');
  const listEl = $('[data-list]');
  const emptyEl = $('[data-empty]');
  const pickedNote = $('[data-picked]');
  const toastEl = $('[data-toast]');
  let toastTimer;

  function save() { try { localStorage.setItem(STORE_KEY, JSON.stringify(picked)); } catch (e) { /* storage blocked */ } }
  function toast(msg) {
    toastEl.textContent = msg;
    toastEl.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove('show'), 2200);
  }
  function listMessage() {
    return 'Hi Sahyora, I am interested in:\n' + picked.map((s, i) => `${i + 1}. ${s}`).join('\n') + '\n\nPlease call me back.';
  }
  function render() {
    countEl.textContent = picked.length;
    $$('[data-service]').forEach((b) => b.setAttribute('aria-pressed', picked.includes(b.dataset.service)));
    listEl.innerHTML = '';
    picked.forEach((s) => {
      const li = document.createElement('li');
      li.textContent = s;
      const rm = document.createElement('button');
      rm.type = 'button';
      rm.setAttribute('aria-label', `Remove ${s}`);
      rm.textContent = '×';
      rm.addEventListener('click', () => toggle(s));
      li.appendChild(rm);
      listEl.appendChild(li);
    });
    emptyEl.hidden = picked.length > 0;
    pickedNote.hidden = picked.length === 0;
    pickedNote.textContent = picked.length ? `Also including: ${picked.join(', ')}` : '';
    $('[data-send-list]').href = picked.length ? waLink(listMessage()) : '#';
  }
  function bump() {
    if (!animate) return;
    A.remove(countEl);
    A({ targets: countEl, scale: [1.8, 1], rotate: [-20, 0], duration: 800, easing: 'easeOutElastic(1, .4)' });
  }
  function toggle(service, sourceEl) {
    const i = picked.indexOf(service);
    if (i > -1) { picked.splice(i, 1); toast(`Removed: ${service}`); }
    else {
      picked.push(service);
      toast(`Added to enquiry: ${service}`);
      if (sourceEl && animate) flyToBasket(sourceEl);
    }
    save(); render(); bump();
  }

  // a little gold dot flies from the chip to the Enquiry button
  function flyToBasket(from) {
    const a = from.getBoundingClientRect();
    const b = $('.enquiry-btn').getBoundingClientRect();
    const dot = document.createElement('span');
    Object.assign(dot.style, {
      position: 'fixed', left: a.left + a.width / 2 - 8 + 'px', top: a.top + a.height / 2 - 8 + 'px',
      width: '16px', height: '16px', borderRadius: '50%', background: '#e2a72e', zIndex: 80, pointerEvents: 'none',
      boxShadow: '0 0 0 4px rgba(226,167,46,.3)',
    });
    document.body.appendChild(dot);
    const dx = b.left + b.width - 20 - (a.left + a.width / 2);
    const dy = b.top + b.height / 2 - (a.top + a.height / 2);
    A.timeline({ complete: () => dot.remove() })
      .add({ targets: dot, translateX: dx, duration: 700, easing: 'easeInOutQuad' })
      .add({ targets: dot, translateY: [{ value: Math.min(dy, -60) - 40, duration: 300, easing: 'easeOutQuad' }, { value: dy, duration: 400, easing: 'easeInQuad' }], scale: [1, 0.5] }, 0);
  }

  $$('[data-service]').forEach((b) => b.addEventListener('click', () => toggle(b.dataset.service, b)));

  const drawer = $('#drawer');
  const openDrawer = () => { drawer.classList.add('open'); drawer.setAttribute('aria-hidden', 'false'); $('.drawer-close').focus(); };
  const closeDrawer = () => { drawer.classList.remove('open'); drawer.setAttribute('aria-hidden', 'true'); };
  $$('[data-open-drawer]').forEach((b) => b.addEventListener('click', openDrawer));
  $$('[data-close-drawer]').forEach((b) => b.addEventListener('click', closeDrawer));
  drawer.addEventListener('click', (e) => { if (e.target === drawer) closeDrawer(); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeDrawer(); });
  $('[data-clear]').addEventListener('click', () => { picked = []; save(); render(); });
  $('[data-send-list]').addEventListener('click', (e) => {
    if (!picked.length) { e.preventDefault(); toast('Add a service first'); return; }
    e.currentTarget.target = '_blank';
  });

  /* ---------- contact form → WhatsApp ---------- */
  $('#enquiryForm').addEventListener('submit', (e) => {
    e.preventDefault();
    const f = e.currentTarget;
    let ok = true;
    ['name', 'phone'].forEach((n) => {
      const valid = f[n].value.trim().length > 1;
      f[n].classList.toggle('invalid', !valid);
      if (!valid) ok = false;
    });
    if (!ok) { toast('Please add your name and phone'); return; }
    const parts = [
      `Hi Sahyora, I'm ${f.name.value.trim()} (${f.phone.value.trim()}).`,
      f.place.value.trim() && `Location: ${f.place.value.trim()}`,
      `Need: ${f.division.value}`,
      picked.length && `Services: ${picked.join(', ')}`,
      f.msg.value.trim() && `Details: ${f.msg.value.trim()}`,
    ].filter(Boolean);
    window.open(waLink(parts.join('\n')), '_blank', 'noopener');
  });

  render();
})();
