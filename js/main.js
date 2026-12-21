/* Sahyora: interactions built on anime.js v3 */
(function () {
  'use strict';

  // ======= EDIT THESE =======
  const CONFIG = {
    whatsapp: '918867827244', // main WhatsApp (Karthik). Country code + number, no "+" or spaces.
  };
  // ==========================

  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const A = window.anime;
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const animate = !!A && !reduced;
  if (!animate) document.documentElement.classList.remove('js');

  const waLink = (text, to = CONFIG.whatsapp) => `https://wa.me/${to}?text=${encodeURIComponent(text)}`;
  $$('[data-year]').forEach((el) => (el.textContent = new Date().getFullYear()));

  /* analytics: shared helpers live in js/analytics.js (page views, link clicks, sections, FAQ) */
  const track = (name, params) => { if (window.sahyoraTrack) window.sahyoraTrack(name, params); };
  const whereIs = (el) => (window.sahyoraWhere ? window.sahyoraWhere(el) : 'other');

  /* ---------------- header ---------------- */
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
  $$('a', links).forEach((a) => a.addEventListener('click', () => { burger.setAttribute('aria-expanded', 'false'); links.classList.remove('open'); }));

  $$('[data-wa]').forEach((el) => {
    el.href = waLink(el.dataset.wa, el.dataset.waTo || CONFIG.whatsapp);
    el.target = '_blank';
    el.rel = 'noopener';
  });

  /* ---------------- helpers ---------------- */
  function prepLines(root) {
    $$('.ln', root).forEach((p) => {
      const len = p.getTotalLength ? p.getTotalLength() : 0;
      p.style.strokeDasharray = len;
      p.style.strokeDashoffset = len;
    });
  }
  function drawLines(root, duration = 1400, stagger = 90) {
    return A({ targets: $$('.ln', root), strokeDashoffset: [A.setDashoffset, 0], duration, delay: A.stagger(stagger), easing: 'easeInOutCubic' });
  }

  /* ---------------- hero: dot grid (anime.js stagger grid) ---------------- */
  const hero = $('.hero');
  const dotsEl = $('[data-dots]');
  let grid = [0, 0];
  let dots = [];
  const PITCH = 32;

  function buildDots() {
    let cols = Math.ceil(hero.clientWidth / PITCH);
    let rows = Math.ceil(hero.clientHeight / PITCH);
    while (cols * rows > 1100) { cols = Math.ceil(cols * 0.92); rows = Math.ceil(rows * 0.92); }
    grid = [cols, rows];
    dotsEl.style.gridTemplateColumns = `repeat(${cols}, ${PITCH}px)`;
    dotsEl.innerHTML = '<i></i>'.repeat(cols * rows);
    dots = $$('i', dotsEl);
  }
  function ripple(from) {
    if (!animate || !dots.length) return;
    A.remove(dots);
    A({
      targets: dots,
      scale: [{ value: 2.6, easing: 'easeOutSine', duration: 260 }, { value: 1, easing: 'easeOutElastic(1, .55)', duration: 1100 }],
      opacity: [{ value: 0.55, easing: 'easeOutSine', duration: 260 }, { value: 0.18, easing: 'easeOutQuad', duration: 1100 }],
      delay: A.stagger(34, { grid, from }),
    });
  }
  function dotIndexAt(x, y) {
    const first = dots[0].getBoundingClientRect();
    const col = Math.max(0, Math.min(grid[0] - 1, Math.round((x - first.left) / PITCH)));
    const row = Math.max(0, Math.min(grid[1] - 1, Math.round((y - first.top) / PITCH)));
    return row * grid[0] + col;
  }
  if (animate) {
    buildDots();
    let heroVisible = true;
    setInterval(() => { if (heroVisible && !document.hidden) ripple(Math.floor(Math.random() * dots.length)); }, 4200);
    new IntersectionObserver(([e]) => (heroVisible = e.isIntersecting)).observe(hero);
    hero.addEventListener('click', (e) => { if (!e.target.closest('a, button')) ripple(dotIndexAt(e.clientX, e.clientY)); });
    let rs;
    window.addEventListener('resize', () => { clearTimeout(rs); rs = setTimeout(buildDots, 250); });
  }

  /* ---------------- scale fixed-size mockups to their box (keeps them crisp on phones) ---------------- */
  const fitters = $$('[data-scale]');
  const fit = () => fitters.forEach((c) => c.style.setProperty('--s', c.clientWidth / +c.dataset.scale));
  fit();
  if ('ResizeObserver' in window) { const ro = new ResizeObserver(fit); fitters.forEach((c) => ro.observe(c)); }
  else window.addEventListener('resize', fit);

  /* ---------------- hero intro ---------------- */
  $$('.hero-title .line').forEach((l) => (l.innerHTML = `<span>${l.innerHTML}</span>`));
  if (animate) {
    const ems = $$('.hero-title em');
    ems.forEach((e) => e.style.setProperty('--u', 0));
    const line = $('.hv-line');
    const area = $('.hv-area');
    const len = line.getTotalLength();
    line.style.strokeDasharray = len; line.style.strokeDashoffset = len; area.style.opacity = 0;
    const uo = { u: 0 };

    A.timeline({ easing: 'easeOutExpo' })
      .add({ targets: '.hero-title .line > span', translateY: ['110%', '0%'], duration: 1200, delay: A.stagger(120) })
      .add({ targets: ['.hero-sub', '.hero-cta', '.hero-calls', '.hero-tags'], opacity: [0, 1], translateY: [26, 0], duration: 900, delay: A.stagger(100) }, '-=700')
      .add({ targets: '.hv-browser', opacity: [0, 1], translateY: [80, 0], rotate: [-6, 0], duration: 1300 }, 200)
      .add({ targets: '.hv-phone', opacity: [0, 1], translateY: [120, 0], rotate: [8, 0], duration: 1300 }, 400)
      .add({ targets: '.hv-civil', opacity: [0, 1], translateY: [60, 0], scale: [0.9, 1], duration: 1200 }, 700)
      .add({ targets: line, strokeDashoffset: [len, 0], duration: 1600, easing: 'easeInOutCubic' }, 800)
      .add({ targets: area, opacity: [0, 1], duration: 800, easing: 'linear' }, 1800);
    A({ targets: uo, u: 1, delay: 1000, duration: 800, easing: 'easeInOutQuart', update: () => ems.forEach((e) => e.style.setProperty('--u', uo.u)) });

    // KPI numbers count up
    const leadsEl = $('[data-leads]');
    let leads = +leadsEl.dataset.num;
    $$('.hv-kpis b').forEach((b, i) => {
      const o = { v: 0 };
      A({ targets: o, v: +b.dataset.num, round: 1, duration: 2000, delay: 1100 + i * 150, easing: 'easeOutExpo', update: () => (b.textContent = o.v.toLocaleString('en-IN')) });
    });

    // dot travels along the chart
    const dot = $('.hv-dot');
    const pt = { p: 0 };
    A({ targets: pt, p: 1, duration: 3800, delay: 2400, loop: true, direction: 'alternate', easing: 'easeInOutSine', update: () => { const q = line.getPointAtLength(pt.p * len); dot.setAttribute('cx', q.x); dot.setAttribute('cy', q.y); } });

    // URL bar types different business names
    const typeEl = $('[data-type]');
    const words = ['yourbusiness.in', 'yourhomestay.in', 'yourshop.in', 'yourclinic.in'];
    let w = 0;
    const typeWord = (word, i = 0) => {
      typeEl.textContent = word.slice(0, i);
      if (i < word.length) return setTimeout(() => typeWord(word, i + 1), 70);
      setTimeout(() => eraseWord(word, word.length), 2600);
    };
    const eraseWord = (word, i) => {
      typeEl.textContent = word.slice(0, i);
      if (i > 0) return setTimeout(() => eraseWord(word, i - 1), 35);
      w = (w + 1) % words.length;
      typeWord(words[w]);
    };
    setTimeout(() => eraseWord(words[0], words[0].length), 3200);

    // a cursor clicks "Book now" and a new lead arrives
    const cursor = $('.hv-cursor');
    const click = $('.hv-click');
    const plus = $('.hv-plus');
    const book = $('.hv-book');
    const tx = book.offsetLeft + book.offsetWidth / 2;
    const ty = book.offsetTop + book.offsetHeight / 2;
    A.timeline({ loop: true, delay: 2800, loopComplete: () => { leads += 1; leadsEl.textContent = leads; A({ targets: leadsEl, scale: [1.4, 1], color: ['#1e8a5c', '#0b2e23'], duration: 700, easing: 'easeOutBack' }); } })
      .add({ targets: cursor, translateX: [300, tx - 4], translateY: [290, ty - 3], opacity: [0, 1], duration: 1200, easing: 'easeInOutQuad' })
      .add({ targets: cursor, scale: [1, 0.82, 1], duration: 280, easing: 'easeInOutQuad' })
      .add({ targets: book, scale: [1, 0.9, 1], duration: 320, easing: 'easeInOutQuad' }, '-=280')
      .add({ targets: click, translateX: [tx - 15, tx - 15], translateY: [ty - 15, ty - 15], scale: [0.2, 2.2], opacity: [1, 0], duration: 650, easing: 'easeOutQuad' }, '-=320')
      .add({ targets: plus, translateX: [tx - 34, tx - 34], translateY: [ty + 6, ty + 30], opacity: [0, 1], duration: 450, easing: 'easeOutBack' }, '-=500')
      .add({ targets: plus, opacity: 0, duration: 400, easing: 'linear' }, '+=700')
      .add({ targets: cursor, translateX: 330, translateY: 330, opacity: 0, duration: 900, easing: 'easeInQuad' }, '-=500')
      .add({ duration: 2200 });

    // notifications pop in one by one, forever
    const notifs = $$('.hv-notif');
    A.timeline({ loop: true, delay: 1600 })
      .add({ targets: notifs, opacity: [0, 1], translateY: [30, 0], scale: [0.85, 1], duration: 700, delay: A.stagger(900), easing: 'easeOutBack' })
      .add({ targets: notifs, opacity: 0, translateX: [0, 40], duration: 500, delay: A.stagger(80), easing: 'easeInQuad' }, '+=2600');

    // civil card: house drawing and progress loop
    const house = $('.hv-house path');
    A({ targets: house, strokeDashoffset: [A.setDashoffset, 0], duration: 2200, delay: 1400, loop: true, direction: 'alternate', endDelay: 1400, easing: 'easeInOutCubic' });
    A({ targets: '.hv-prog i', width: ['0%', '100%'], duration: 3200, delay: 1400, loop: true, endDelay: 900, easing: 'easeInOutQuad' });

    A({ targets: '.hv-phone', translateY: [8, -8], direction: 'alternate', loop: true, duration: 3600, easing: 'easeInOutSine', delay: 1800 });
    A({ targets: '.hv-civil', translateY: [-5, 5], direction: 'alternate', loop: true, duration: 3000, easing: 'easeInOutSine', delay: 2000 });
  }

  /* ---------------- sticky showcase ---------------- */
  const steps = $$('.sc-step');
  const screens = $$('.screen');
  const urlEl = $('[data-url]');
  const progress = $('[data-progress]');
  let current = 0;
  steps[0].classList.add('is-active');

  function showScreen(i) {
    if (i === current) return;
    const prev = screens[current];
    const next = screens[i];
    current = i;
    steps.forEach((s, k) => s.classList.toggle('is-active', k === i));
    urlEl.textContent = next.dataset.url;
    progress.style.width = `${(i + 1) * 25}%`;
    if (!animate) { prev.classList.remove('is-active'); next.classList.add('is-active'); return; }
    A.remove([prev, next]);
    A({ targets: prev, opacity: 0, translateY: -24, duration: 300, easing: 'easeInQuad', complete: () => { if (prev !== screens[current]) prev.classList.remove('is-active'); } });
    next.classList.add('is-active');
    A({ targets: next, opacity: [0, 1], translateY: [30, 0], duration: 700, delay: 120, easing: 'easeOutExpo' });
    A({ targets: next.children, opacity: [0, 1], translateY: [24, 0], scale: [0.96, 1], duration: 800, delay: A.stagger(90, { start: 200 }), easing: 'easeOutExpo' });
    if (next.classList.contains('s-web')) {
      A({ targets: $('.w-booking', next), translateY: [40, 0], opacity: [0, 1], duration: 800, delay: 450, easing: 'easeOutBack' });
      A({ targets: $$('.w-feats > div', next), translateY: [30, 0], opacity: [0, 1], duration: 700, delay: A.stagger(100, { start: 600 }), easing: 'easeOutExpo' });
    }
    if (next.classList.contains('s-app')) {
      A({ targets: $$('.a-order', next), translateX: [-40, 0], opacity: [0, 1], delay: A.stagger(120, { start: 450 }), duration: 700, easing: 'easeOutBack' });
      A({ targets: $$('.a-bars i', next), scaleY: [0, 1], delay: A.stagger(70, { start: 500 }), duration: 800, easing: 'easeOutBack' });
      A({ targets: $('.a-push', next), translateY: [-30, 0], opacity: [0, 1], duration: 700, delay: 300, easing: 'easeOutBack' });
    }
    if (next.classList.contains('s-seo')) {
      A({ targets: $('.g-ad', next), scale: [0.92, 1], duration: 900, delay: 400, easing: 'easeOutElastic(1, .6)' });
      A({ targets: $('.g-main-pin', next), translateY: [-40, 0], duration: 900, delay: 700, easing: 'easeOutBounce' });
      A({ targets: $$('.g-kpis span', next), translateY: [20, 0], opacity: [0, 1], delay: A.stagger(90, { start: 800 }), duration: 600, easing: 'easeOutBack' });
    }
    if (next.classList.contains('s-social')) {
      A({ targets: $$('.m-grid i', next), scale: [0, 1], delay: A.stagger(60, { grid: [4, 2], from: 'center', start: 350 }), duration: 600, easing: 'easeOutBack' });
      A({ targets: $('.m-heart', next), opacity: [0, 1, 0], scale: [0.2, 1.4, 1], translateY: [0, -30], duration: 1400, delay: 1100, easing: 'easeOutQuad' });
    }
  }

  const stepIO = new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) showScreen(+e.target.dataset.step); });
  }, { rootMargin: '-45% 0px -45% 0px' });
  steps.forEach((s) => stepIO.observe(s));

  /* ---------------- scroll reveals ---------------- */
  if (animate) { $$('.ico').forEach(prepLines); $$('.cv-art').forEach(prepLines); }

  const revealers = [
    ['.head', (el) => A({ targets: el.children, opacity: [0, 1], translateY: [40, 0], duration: 1000, delay: A.stagger(110), easing: 'easeOutExpo' })],
    ['[data-bento]', (el) => {
      const tiles = $$('.tile', el);
      A({ targets: tiles, opacity: [0, 1], translateY: [70, 0], scale: [0.88, 1], duration: 1100, delay: A.stagger(70), easing: 'easeOutExpo' });
      tiles.forEach((t, i) => setTimeout(() => drawLines(t, 1200, 60), 200 + i * 70));
      A({ targets: $$('.add', el), scale: [0, 1], rotate: [-180, 0], duration: 900, delay: A.stagger(70, { start: 500 }), easing: 'easeOutBack' });
    }],
    ['[data-pkgs]', (el) => A({ targets: $$('.pkg', el), opacity: [0, 1], translateY: [90, 0], rotateX: [-25, 0], duration: 1200, delay: A.stagger(130, { from: 'center' }), easing: 'easeOutExpo' })],
    ['[data-steps]', (el) => {
      const p = { v: 0 };
      el.style.setProperty('--p', 0);
      A({ targets: p, v: 1, duration: 1800, easing: 'easeInOutQuart', update: () => el.style.setProperty('--p', p.v) });
      A({ targets: $$('li', el), opacity: [0, 1], translateY: [40, 0], duration: 900, delay: A.stagger(220), easing: 'easeOutExpo' });
      A({ targets: $$('.st-no', el), scale: [0, 1], duration: 900, delay: A.stagger(220), easing: 'easeOutBack' });
    }],
    ['[data-posters]', (el) => A({ targets: $('.poster', el), opacity: [0, 1], translateY: [80, 0], rotate: [6, -3], scale: [0.9, 1], duration: 1300, easing: 'easeOutExpo' })],
    ['[data-civil]', (el) => {
      const cards = $$('.cv', el);
      A({ targets: cards, opacity: [0, 1], translateY: [60, 0], duration: 1000, delay: A.stagger(110), easing: 'easeOutExpo' });
      cards.forEach((c, i) => setTimeout(() => drawLines(c, 1300, 120), 250 + i * 110));
      A({ targets: '.fleet', opacity: [0, 1], translateY: [20, 0], duration: 800, delay: 600, easing: 'easeOutExpo' });
    }],
  ];
  const revealIO = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      revealIO.unobserve(e.target);
      const r = revealers.find(([sel]) => e.target.matches(sel));
      if (r && animate) r[1](e.target);
    });
  }, { threshold: 0.1, rootMargin: '0px 0px -6% 0px' });
  revealers.forEach(([sel]) => $$(sel).forEach((el) => revealIO.observe(el)));

  // civil cards: chips pop when a card is opened
  $$('.cv').forEach((d) => d.addEventListener('toggle', () => {
    if (d.open && animate) A({ targets: $$('.chips li', d), opacity: [0, 1], scale: [0.4, 1], translateY: [16, 0], rotate: () => [A.random(-12, 12), 0], duration: 800, delay: A.stagger(40), easing: 'easeOutElastic(1, .6)' });
  }));

  /* ---------------- phone carousel progress for the full menu ---------------- */
  const bento = $('[data-bento]');
  const bentoBar = $('[data-bento-progress]');
  if (bento && bentoBar) {
    const upd = () => {
      const max = bento.scrollWidth - bento.clientWidth;
      const vis = bento.clientWidth / bento.scrollWidth;
      bentoBar.style.width = `${Math.max(vis, 0.1) * 100}%`;
      bentoBar.style.transform = `translateX(${max > 0 ? (bento.scrollLeft / max) * (1 / Math.max(vis, 0.1) - 1) * 100 : 0}%)`;
    };
    bento.addEventListener('scroll', upd, { passive: true });
    window.addEventListener('resize', upd);
    upd();
  }

  /* ---------------- magnetic primary buttons ---------------- */
  if (animate && window.matchMedia('(hover: hover)').matches) {
    $$('.btn-accent, .enquiry-btn').forEach((b) => {
      b.addEventListener('mousemove', (e) => {
        const r = b.getBoundingClientRect();
        A.remove(b);
        A({ targets: b, translateX: (e.clientX - r.left - r.width / 2) * 0.25, translateY: (e.clientY - r.top - r.height / 2) * 0.35, duration: 300, easing: 'easeOutQuad' });
      });
      b.addEventListener('mouseleave', () => { A.remove(b); A({ targets: b, translateX: 0, translateY: 0, duration: 800, easing: 'easeOutElastic(1, .4)' }); });
    });
  }

  /* ---------------- enquiry basket ---------------- */
  const KEY = 'sahyora-enquiry';
  let picked = [];
  try { picked = JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { picked = []; }
  const countEl = $('[data-count]');
  const listEl = $('[data-list]');
  const emptyEl = $('[data-empty]');
  const pickedNote = $('[data-picked]');
  const sendBtn = $('[data-send-list]');
  const toastEl = $('[data-toast]');
  let toastTimer;
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(picked)); } catch (e) { /* storage blocked */ } };
  function toast(msg) { toastEl.textContent = msg; toastEl.classList.add('show'); clearTimeout(toastTimer); toastTimer = setTimeout(() => toastEl.classList.remove('show'), 2200); }
  // Pre-written WhatsApp message, filled with the services the visitor picked
  const listMessage = () => [
    'Hello Sahyora team,',
    '',
    "I visited your website and I'm interested in the following service" + (picked.length > 1 ? 's' : '') + ':',
    '',
    ...picked.map((s, i) => `${i + 1}. ${s}`),
    '',
    'Could you please share the details, pricing and next steps? You can reach me on this WhatsApp number.',
    '',
    'Thank you!',
  ].join('\n');

  function render() {
    countEl.textContent = picked.length;
    $$('[data-service]').forEach((b) => b.setAttribute('aria-pressed', picked.includes(b.dataset.service)));
    listEl.innerHTML = '';
    picked.forEach((s) => {
      const li = document.createElement('li');
      li.textContent = s;
      const rm = document.createElement('button');
      rm.type = 'button'; rm.textContent = '×'; rm.setAttribute('aria-label', `Remove ${s}`);
      rm.addEventListener('click', () => toggle(s));
      li.appendChild(rm);
      listEl.appendChild(li);
    });
    emptyEl.hidden = picked.length > 0;
    pickedNote.hidden = !picked.length;
    pickedNote.textContent = picked.length ? `Also including: ${picked.join(', ')}` : '';
    sendBtn.href = picked.length ? waLink(listMessage()) : '#';
  }
  function bump() {
    if (!animate) return;
    A.remove(countEl);
    A({ targets: countEl, scale: [1.9, 1], rotate: [-25, 0], duration: 900, easing: 'easeOutElastic(1, .4)' });
  }
  function toggle(service, el) {
    const i = picked.indexOf(service);
    if (i > -1) { picked.splice(i, 1); track('remove_from_enquiry', { service }); }
    else { picked.push(service); track('add_to_enquiry', { service, link_location: el ? whereIs(el) : 'enquiry_drawer' }); }
    if (el && animate) A({ targets: el, scale: [0.85, 1], duration: 500, easing: 'easeOutBack' });
    save(); render(); bump();
  }
  $$('[data-service]').forEach((b) => b.addEventListener('click', () => toggle(b.dataset.service, b)));
  const fabWa = $('.fab-wa');
  fabWa.addEventListener('click', () => { fabWa.href = picked.length ? waLink(listMessage()) : waLink(fabWa.dataset.wa); });

  /* ---------------- theme switch (mustard / green) ---------------- */
  const root = document.documentElement;
  const themeBtn = $('[data-theme-toggle]');
  const syncTheme = () => themeBtn.setAttribute('aria-label', `Colour theme: ${root.dataset.theme}. Switch to ${root.dataset.theme === 'mustard' ? 'green' : 'mustard'}`);
  syncTheme();
  themeBtn.addEventListener('click', () => {
    root.dataset.theme = root.dataset.theme === 'mustard' ? 'green' : 'mustard';
    try { localStorage.setItem('sahyora-theme', root.dataset.theme); } catch (e) { /* storage blocked */ }
    syncTheme();
  });

  const drawer = $('#drawer');
  const openDrawer = () => { drawer.classList.add('open'); drawer.setAttribute('aria-hidden', 'false'); $('.drawer-close').focus(); };
  const closeDrawer = () => { drawer.classList.remove('open'); drawer.setAttribute('aria-hidden', 'true'); };
  $$('[data-open-drawer]').forEach((b) => b.addEventListener('click', () => { openDrawer(); track('enquiry_drawer_open', { items_count: picked.length }); }));
  $$('[data-close-drawer]').forEach((b) => b.addEventListener('click', closeDrawer));
  drawer.addEventListener('click', (e) => { if (e.target === drawer) closeDrawer(); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeDrawer(); });
  $('[data-clear]').addEventListener('click', () => { picked = []; save(); render(); });
  sendBtn.addEventListener('click', (e) => {
    if (!picked.length) { e.preventDefault(); toast('Add a service first'); return; }
    sendBtn.target = '_blank';
    track('whatsapp_click', { link_location: 'enquiry_drawer', contact_person: CONFIG.whatsapp });
    track('generate_lead', { method: 'whatsapp_enquiry_list', items_count: picked.length, services: picked.join(', ').slice(0, 100) });
  });

  /* ---------------- contact form → WhatsApp ---------------- */
  $('#enquiryForm').addEventListener('submit', (e) => {
    e.preventDefault();
    const f = e.currentTarget;
    let ok = true;
    ['name', 'phone'].forEach((n) => { const v = f[n].value.trim().length > 1; f[n].classList.toggle('invalid', !v); if (!v) ok = false; });
    if (!ok) { toast('Please add your name and phone'); track('form_error', { form: 'enquiry' }); return; }
    track('generate_lead', { method: 'whatsapp_form', service_category: f.division.value, items_count: picked.length });
    const msg = [
      'Hello Sahyora team,',
      '',
      `My name is ${f.name.value.trim()} and my phone number is ${f.phone.value.trim()}.`,
      f.place.value.trim() ? `Location: ${f.place.value.trim()}` : null,
      `I need help with: ${f.division.value}`,
      picked.length ? ['', "Services I'm interested in:", ...picked.map((s, i) => `${i + 1}. ${s}`)].join('\n') : null,
      f.msg.value.trim() ? `\nDetails: ${f.msg.value.trim()}` : null,
      '',
      'Please get back to me with the details and next steps. Thank you!',
    ].filter((x) => x !== null).join('\n');
    window.open(waLink(msg), '_blank', 'noopener');
  });

  render();
})();
