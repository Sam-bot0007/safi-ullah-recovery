{
  const menu = document.querySelector('.menu'), nav = document.getElementById('nav');
  menu.addEventListener('click', () => {
    nav.style.top = document.querySelector('.top').getBoundingClientRect().bottom + 'px';
    const open = nav.classList.toggle('open');
    menu.setAttribute('aria-expanded', open);
  });

  // "Send my location": asks the phone for its position, then offers a WhatsApp link with it filled in.
  // Nothing is stored or sent by the website; the driver presses send in WhatsApp.
  document.querySelectorAll('.loc').forEach(box => {
    const find = box.querySelector('.find'), send = box.querySelector('.send'), status = box.querySelector('.st');
    const base = 'https://wa.me/' + box.dataset.wa + '?text=';
    const fallback = () => {
      status.textContent = "We couldn't read your location. Open WhatsApp, then use the attach button and choose Location, or just call.";
      send.querySelector('span').textContent = 'Open WhatsApp';
      send.href = base + encodeURIComponent('Hi, I need vehicle recovery. My location is: ');
      send.hidden = false; find.disabled = false;
    };
    find.addEventListener('click', () => {
      if (!navigator.geolocation) return fallback();
      status.textContent = 'Finding you. Tap Allow if your phone asks.';
      find.disabled = true;
      navigator.geolocation.getCurrentPosition(p => {
        const at = p.coords.latitude.toFixed(6) + ',' + p.coords.longitude.toFixed(6);
        send.href = base + encodeURIComponent('Hi, I need vehicle recovery. I am here: https://maps.google.com/?q=' + at);
        send.querySelector('span').textContent = 'Send my location on WhatsApp';
        status.textContent = 'Found you, to within about ' + Math.round(p.coords.accuracy) + ' metres. Now send it.';
        send.hidden = false; find.hidden = true; send.focus();
      }, fallback, { enableHighAccuracy: true, timeout: 12000, maximumAge: 60000 });
    });
  });

  // Request form: turns the answers into a WhatsApp message. Nothing is sent by the website.
  const form = document.getElementById('req');
  if (form) {
    const $ = id => document.getElementById(id), go = $('f-go'), note = form.querySelector('.note');
    const ids = ['f-name', 'f-tel', 'f-where', 'f-need', 'f-msg'], start = note.textContent;
    const sync = () => {
      const v = Object.fromEntries(ids.map(i => [i, $(i).value.trim()]));
      const lines = ['Hi, I need: ' + v['f-need'], v['f-where'] && 'Vehicle location: ' + v['f-where'], v['f-msg'] && 'Details: ' + v['f-msg'], v['f-name'] && 'Name: ' + v['f-name'], v['f-tel'] && 'Phone: ' + v['f-tel']];
      go.href = 'https://wa.me/' + form.dataset.wa + '?text=' + encodeURIComponent(lines.filter(Boolean).join('\n'));
      try { sessionStorage.setItem('request', JSON.stringify(v)); } catch {}
    };
    try { const old = JSON.parse(sessionStorage.getItem('request') || '{}'); ids.forEach(i => { if (old[i]) $(i).value = old[i]; }); } catch {}
    form.addEventListener('input', () => { note.textContent = start; note.classList.remove('bad'); sync(); });
    form.addEventListener('submit', e => { e.preventDefault(); go.click(); });
    go.addEventListener('click', e => {
      if ($('f-where').value.trim()) return;
      e.preventDefault(); note.textContent = 'Tell us where the vehicle is, so we can find you.'; note.classList.add('bad'); $('f-where').focus();
    });
    sync();
  }

  // Scrap form: same idea, with its own questions. Nothing is sent by the website.
  const scrap = document.getElementById('scrap');
  if (scrap) {
    const go = scrap.querySelector('.go'), note = scrap.querySelector('.note'), start = note.textContent;
    const fields = [...scrap.querySelectorAll('[data-k]')];
    const sync = () => {
      const lines = fields.filter(f => f.value.trim()).map(f => f.dataset.k + ': ' + f.value.trim());
      go.href = 'https://wa.me/' + scrap.dataset.wa + '?text=' + encodeURIComponent([scrap.dataset.hi, ...lines].join('\n'));
    };
    scrap.addEventListener('input', () => { note.textContent = start; note.classList.remove('bad'); sync(); });
    scrap.addEventListener('submit', e => { e.preventDefault(); go.click(); });
    go.addEventListener('click', e => {
      const miss = fields.find(f => f.dataset.need && !f.value.trim());
      if (!miss) return;
      e.preventDefault(); note.textContent = miss.dataset.need; note.classList.add('bad'); miss.focus();
    });
    sync();
  }

  // Guides: pressed state helper, warning lights, stopping distance, quiz, search, contents list
  const press = (box, b) => box.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
  const lamps = document.querySelector('.lamps');
  if (lamps) lamps.querySelector('.flt').addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    press(lamps, b); lamps.querySelectorAll('li').forEach(li => { li.hidden = b.dataset.f !== 'all' && li.dataset.c !== b.dataset.f; });
  });
  const stop = document.getElementById('stop');
  if (stop) {
    const T = {20: [6, 6], 30: [9, 14], 40: [12, 24], 50: [15, 38], 60: [18, 55], 70: [21, 75]}, sp = stop.querySelector('input');
    let m = 1;
    const draw = () => {
      const [t, b] = T[sp.value], tot = (t + b) * m, max = m === 10 ? 960 : 192, pc = v => v / max * 100 + '%', br = tot - t;
      stop.querySelector('#spv').textContent = sp.value + ' mph';
      const th = stop.querySelector('.th'), bk = stop.querySelector('.br');
      th.style.width = pc(t); bk.style.left = pc(t); bk.style.width = pc(br); stop.querySelector('em').style.left = 'max(54px,' + pc(tot) + ')';
      stop.querySelector('.out').innerHTML = '<b>' + (m === 1 ? '' : m === 2 ? 'At least ' : 'Up to ') + tot + ' metres</b> to stop. That\'s about ' + Math.round(tot / 4) + ' car lengths' + (m === 1 ? ': ' + t + ' metres thinking, ' + b + ' metres braking.' : m === 2 ? ', at least double the dry distance.' : ', up to ten times the dry distance.');
    };
    sp.addEventListener('input', draw);
    stop.querySelector('.flt').addEventListener('click', e => { const b = e.target.closest('button'); if (b) { m = +b.dataset.m; press(stop, b); draw(); } });
    draw();
  }
  const quiz = document.getElementById('quiz');
  if (quiz) quiz.addEventListener('change', e => {
    const f = e.target.closest('fieldset'), L = f.querySelectorAll('label'), a = +f.dataset.a, v = +e.target.value;
    L[a].classList.add('yes'); if (v !== a) L[v].classList.add('no'); f.dataset.r = v === a ? 1 : 0;
    f.querySelectorAll('input').forEach(i => { i.disabled = true; }); f.querySelector('.why2').hidden = false;
    const all = quiz.querySelectorAll('fieldset'), done = quiz.querySelectorAll('[data-r]').length, ok = quiz.querySelectorAll('[data-r="1"]').length;
    quiz.querySelector('.score').textContent = done < all.length ? ok + ' right so far, ' + (all.length - done) + ' to go.' : 'You got ' + ok + ' out of ' + all.length + '. ' + (ok === all.length ? 'You could teach this.' : ok > 5 ? 'Good going. Read the ones you missed.' : 'Worth a read of the guides below.');
  });
  const gq = document.getElementById('gq');
  if (gq) {
    const box = document.querySelector('.gf .flt'); let c = 'all';
    const run = () => {
      const w = gq.value.trim().toLowerCase().split(/\s+/).filter(Boolean); let n = 0;
      document.querySelectorAll('.gsec').forEach(s => {
        let h = 0; s.querySelectorAll('.gc').forEach(g => { const ok = (c === 'all' || g.dataset.g === c) && w.every(x => g.dataset.q.includes(x)); g.hidden = !ok; h += ok; });
        s.hidden = !h; n += h;
      });
      document.querySelector('.gf .fnote').textContent = w.length || c !== 'all' ? (n ? n + (n === 1 ? ' guide' : ' guides') : 'Nothing on that yet. Try another word, or call and ask.') : '';
    };
    gq.addEventListener('input', run);
    box.addEventListener('click', e => { const b = e.target.closest('button'); if (b) { c = b.dataset.f; press(box, b); run(); } });
    run();
  }
  const toc = document.querySelectorAll('.toc a');
  if (toc.length && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) toc.forEach(a => a.classList.toggle('on', a.hash === '#' + x.target.id)); }), {rootMargin: '-15% 0px -70%'});
    document.querySelectorAll('.prose h2[id]').forEach(h => io.observe(h));
  }

  // Search box on Areas We Cover and the sitemap
  const find = document.getElementById('find');
  if (find) {
    const boros = [...document.querySelectorAll('.finder .boro')], note = document.querySelector('.fnote');
    const run = () => {
      const q = find.value.trim().toLowerCase().replace(/\s+/g, ' ');
      const pc = q.match(/^([a-z]{1,2}\d{1,2})( \d[a-z]{0,2}| ?\d[a-z]{1,2})?$/), want = pc ? pc[1] : q;
      let n = 0;
      boros.forEach(b => {
        let here = 0;
        b.querySelectorAll('[data-q]').forEach(li => {
          const hit = !q || (pc ? li.dataset.q.split(' ').includes(want) : li.dataset.q.includes(q));
          li.hidden = !hit; here += hit;
        });
        b.hidden = !here; n += here;
      });
      note.textContent = !q ? '' : n ? n + (n === 1 ? ' match' : ' matches') : 'No match here. Call us and ask, because we go further than this list.';
    };
    find.addEventListener('input', run);
    find.addEventListener('keydown', e => { if (e.key === 'Enter') { const a = document.querySelector('.finder li:not([hidden]) a'); if (find.value.trim() && a) a.click(); } });
    run();
  }

  // Problem picker (arrow keys work too)
  const tabs = [...document.querySelectorAll('.tabs [role=tab]')];
  const pick = t => tabs.forEach(x => {
    const on = x === t;
    x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1;
    document.getElementById(x.getAttribute('aria-controls')).hidden = !on;
  });
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => {
      pick(t);
      const panel = document.getElementById(t.getAttribute('aria-controls'));
      if (innerWidth < 861) panel.scrollIntoView({ block: 'center', behavior: 'smooth' });
    });
    t.addEventListener('keydown', e => {
      const d = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
      if (!d) return;
      e.preventDefault(); const n = tabs[(i + d + tabs.length) % tabs.length]; pick(n); n.focus();
    });
  });

  // Floating WhatsApp button
  const fab = document.querySelector('.fab'), chat = document.getElementById('chat');
  const show = on => { chat.hidden = !on; fab.setAttribute('aria-expanded', on); };
  fab.addEventListener('click', () => show(chat.hidden));
  chat.querySelector('.cx').addEventListener('click', () => { show(false); fab.focus(); });
  addEventListener('keydown', e => { if (e.key === 'Escape' && !chat.hidden) { show(false); fab.focus(); } });
  document.addEventListener('click', e => { if (!chat.hidden && !e.target.closest('.float')) show(false); });

  // Card glow follows the pointer
  document.querySelectorAll('.card,.rows>div').forEach(el => el.addEventListener('pointermove', e => {
    const b = el.getBoundingClientRect();
    el.style.setProperty('--mx', e.clientX - b.left + 'px'); el.style.setProperty('--my', e.clientY - b.top + 'px');
  }));

  // Call button joins the menu once the header has scrolled away; the truck drives along the steps
  const top = document.querySelector('.top'), roads = [...document.querySelectorAll('.road')];
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let queued = false;
  const onScroll = () => {
    queued = false;
    nav.classList.toggle('stuck', innerWidth > 860 && top.getBoundingClientRect().bottom < 0);
    roads.forEach(r => {
      const x = calm ? 0 : Math.min(1, Math.max(0, (innerHeight * .92 - r.getBoundingClientRect().top) / (innerHeight * .55)));
      r.style.setProperty('--x', x);
      const li = r.previousElementSibling.children;
      [...li].forEach((l, i) => l.classList.toggle('on', x >= i / li.length));
    });
  };
  addEventListener('scroll', () => { if (!queued) { queued = true; requestAnimationFrame(onScroll); } }, { passive: true });
  addEventListener('resize', onScroll); onScroll();

  // Sections lift gently into place
  if (!calm && 'IntersectionObserver' in window) {
    const seen = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return;
      seen.unobserve(e.target); e.target.classList.add('up');
      setTimeout(() => e.target.classList.remove('rise', 'up'), 700);
    }), { rootMargin: '0px 0px -6% 0px' });
    document.querySelectorAll('.head,.cards>a,.rows>div,.why li,.split>div,.loc,.vs>*,.pick>*').forEach(el => {
      if (el.getBoundingClientRect().top > innerHeight) { el.classList.add('rise'); seen.observe(el); }
    });
  }
}
