/* The film is a list of still pictures. Tapping the gate plays the first few
   (doors opening); after that the scroll position decides which one is shown.
   Between two pictures the page blends them, so few pictures are needed. */
(() => {
  const $ = (s) => document.querySelector(s);
  const film = $('.film').getContext('2d', { alpha: false });
  const backdrop = $('.backdrop').getContext('2d', { alpha: false });
  const scroller = $('.scroller');
  const track = $('.track');
  const song = $('audio');
  const soundBtn = $('.sound');
  const hint = $('.hint');
  const maps = $('.maps');
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  // On most phones the film fills the screen and the backdrop is never seen.
  const covered = matchMedia('(min-aspect-ratio: 1006/2000) and (max-aspect-ratio: 9/16)');

  const info = window.FILM;  // from media/film.js
  let aim = 0;               // where the scroll position wants to be, in seconds
  let time = info.times[0];  // current place in the film, in seconds
  let shown = '';            // what is on the canvas now
  let tapped = false;

  const poster = $('.poster');

  /* ---------- Music ---------- */
  let wantMusic = true;
  const play = () => song.play().catch(() => {});
  function setMusic(on) {
    wantMusic = on;
    soundBtn.setAttribute('aria-pressed', on);
    on ? play() : song.pause();
  }
  soundBtn.addEventListener('click', () => setMusic(!wantMusic));
  document.addEventListener('visibilitychange', () => {
    if (!tapped) return;
    document.hidden ? song.pause() : wantMusic && play();
  });

  /* ---------- Tap on the gate ---------- */
  $('.gate').addEventListener('click', () => {
    if (tapped) return;
    tapped = true;
    setMusic(true);          // must run inside the tap, or phones block the sound
    soundBtn.hidden = false;
    document.body.dataset.state = 'waiting';
    wake();
  });

  /* ---------- Loading ---------- */
  const got = [];            // pictures that have arrived
  const asked = new Set();
  const last = info.times.length - 1;
  // Opened straight from a folder, a page may show pictures but not fetch them.
  const local = location.protocol === 'file:';
  const url = (i) => `${info.dir}/${i}.webp`;
  // The open gate comes first: with that alone the doors can already start to
  // open. Then every 8th picture, every 4th, and so on, each pass smoother.
  const gateOrder = [info.gate];
  for (const gap of [8, 4, 2, 1]) {
    for (let i = gap; i < info.gate; i += gap) if (!gateOrder.includes(i)) gateOrder.push(i);
  }
  const firstPass = gateOrder.slice(0, Math.ceil(info.gate / 4));

  function nextToLoad() {
    if (document.body.dataset.state !== 'open') {
      const i = gateOrder.find((g) => !asked.has(g) && info.times[g] > time);
      if (i !== undefined) return i;
    }
    // Then whatever the guest will see soonest. Every 5th picture is worth
    // fetching early; the rest only when they are at most two scenes away.
    let best = -1, least = Infinity;
    for (let i = info.gate + 1; i <= last; i++) {
      if (asked.has(i)) continue;
      const ahead = info.times[i] - Math.max(aim, info.times[info.gate]);
      const far = ahead < 0 ? -3 * ahead : ahead;
      if ((i - info.gate) % 5 && i !== last && far > 14) continue;
      const cost = (i - info.gate) % 5 && i !== last ? far : far / 6;
      if (cost < least) { least = cost; best = i; }
    }
    return best;
  }
  let loading = 0;
  const tries = [];
  function load() {
    while (loading < 6) {
      const i = nextToLoad();
      if (i < 0) return;
      asked.add(i);
      loading++;
      picture(i).then((pic) => {
        got[i] = pic;
        if (song.preload === 'none' && firstPass.every((g) => got[g])) song.preload = 'auto';
        wake();
      }, () => {
        // A weak signal: let others go ahead and try this one again shortly.
        tries[i] = (tries[i] || 0) + 1;
        setTimeout(() => { asked.delete(i); load(); }, Math.min(150 * 2 ** tries[i], 8000));
      }).then(() => { loading--; load(); });
    }
  }
  async function picture(i) {
    if (local) {
      const img = new Image();
      img.src = url(i);
      await img.decode();
      return img;
    }
    const res = await fetch(url(i));
    if (!res.ok) throw new Error(`${url(i)}: ${res.status}`);
    return res.blob();
  }

  // The closed gate is already on the page.
  poster.decode().then(() => {
    got[0] = poster;
    asked.add(0);
    backdrop.drawImage(poster, 0, 0, 18, 32);
    wake();
  }).catch(() => {});

  /* ---------- Decoding: only the pictures around the current one ---------- */
  const AHEAD = 6, KEEP = 9;
  const ready = new Map();
  const busy = new Set();
  async function decode(pic) {
    if (window.createImageBitmap) return createImageBitmap(pic);
    if (pic instanceof Image) return pic;
    const img = new Image();
    img.src = URL.createObjectURL(pic);
    await img.decode();
    return img;
  }
  function fill(targetTime, hurry) {
    const pos = frameAt(time), target = frameAt(targetTime);
    const here = Math.round(pos), way = target >= pos ? 1 : -1;
    // Scrolling fast: skip pictures instead of falling behind.
    const step = hurry ? Math.min(4, Math.max(1, Math.round(Math.abs(target - pos) / 5))) : 1;
    const reach = Math.max(KEEP, AHEAD * step);
    for (const [i, pic] of ready) {
      if (Math.abs(i - pos) > reach && Math.abs(i - target) > KEEP) {
        pic.close?.();
        ready.delete(i);
      }
    }
    const order = [Math.floor(pos), Math.ceil(pos)];
    if (Math.abs(target - pos) > 4) order.push(Math.round(target));
    for (let d = 1; d <= AHEAD; d++) order.push(here + d * step * way);
    order.push(here - way, here - 2 * way);
    if (!got[here]) order.unshift(nearest(here));
    for (const i of order) {
      if (busy.size >= 4) return;
      if (!got[i] || ready.has(i) || busy.has(i)) continue;
      busy.add(i);
      decode(got[i]).then((pic) => ready.set(i, pic), () => { got[i] = undefined; })
        .finally(() => { busy.delete(i); wake(); });
    }
  }
  function nearest(i) {
    for (let d = 0; d < info.times.length; d++) {
      if (got[i - d]) return i - d;
      if (got[i + d]) return i + d;
    }
    return 0;
  }

  /* ---------- Drawing ---------- */
  function draw() {
    // The closest ready pictures on either side of where we are, blended.
    const reach = document.body.dataset.state === 'open' ? 8 : info.gate;
    const pos = frameAt(time), t = info.times;
    let a = Math.floor(pos), b = Math.ceil(pos);
    while (a > pos - reach && !ready.has(a)) a--;
    while (b < pos + reach && !ready.has(b)) b++;
    if (!ready.has(a)) a = b;
    if (!ready.has(b)) b = a;
    if (!ready.has(a)) return;
    let mix = a === b ? 0 : (time - t[a]) / (t[b] - t[a]);
    if (mix > 0.98) { a = b; mix = 0; }
    if (mix < 0.02) { b = a; mix = 0; }
    const key = `${a} ${b} ${mix.toFixed(2)}`;
    if (key === shown) return;
    if (!shown) film.canvas.style.visibility = 'visible';
    shown = key;
    film.globalAlpha = 1;
    film.drawImage(ready.get(a), 0, 0);
    if (mix) {
      film.globalAlpha = mix;
      film.drawImage(ready.get(b), 0, 0);
    }
  }

  /* ---------- Scroll position <-> film time ---------- */
  let height = 1;            // of one screen, in pixels
  function measure() { height = scroller.clientHeight || 1; }
  function frameAt(when) {
    const t = info.times;
    let lo = 0, hi = t.length - 1;
    if (when <= t[0]) return 0;
    if (when >= t[hi]) return hi;
    while (hi - lo > 1) { const m = (lo + hi) >> 1; t[m] <= when ? lo = m : hi = m; }
    return lo + (when - t[lo]) / (t[hi] - t[lo]);
  }
  function scrollTime() {
    let at = Math.max(0, scroller.scrollTop / height);
    for (const [from, to, span] of info.scroll) {
      if (at <= span) return from + (to - from) * at / span;
      at -= span;
    }
    return info.times[last];
  }

  /* ---------- Main loop: runs only while something is changing ---------- */
  let raf = 0, before = 0, lastScroll = 0, behind = '', behindAt = 0;
  function wake() {
    if (!raf) { before = performance.now(); raf = requestAnimationFrame(tick); }
  }
  function tick(now) {
    raf = 0;
    const dt = Math.min(Math.max(0, now - before), 100);
    before = now;
    const state = document.body.dataset.state;
    const open = info.times[info.gate];
    let target = time, more = false;

    if (state === 'closed' || state === 'waiting') {
      target = open;         // have the open gate ready before the tap
      if (state === 'waiting' && (calm ? got[info.gate] : ready.size > 1)) {
        document.body.dataset.state = 'opening';
        if (calm) { time = open; openDone(); }
        more = true;
      }
    } else if (state === 'opening') {
      // Plays in real time from the tap, with whichever pictures have arrived.
      time = Math.min(time + dt / 1000, open);
      target = open;
      more = true;
      if (time >= open) openDone();
    } else if (state === 'open') {
      target = aim = scrollTime();
      const at = frameAt(target), clean = nearest(Math.round(at));
      // Rest on a real picture, not on a blend of two.
      if (now - lastScroll > 140 || Math.abs(clean - at) > 5) target = info.times[clean];
      const gap = target - time;
      time = Math.abs(gap) < 0.004 ? target : time + gap * (1 - Math.exp(-dt / 85));
      more = time !== target || now - lastScroll <= 160;
      maps.classList.toggle('show', time >= info.mapsFrom);
      load();
    }
    fill(target, state === 'open');
    draw();
    // Blurring is costly, so the backdrop follows a few times a second.
    if (!covered.matches && shown !== behind && (!more || now - behindAt > 120)) {
      behind = shown;
      behindAt = now;
      backdrop.drawImage(film.canvas, 0, 0, 18, 32);
    }
    if (more && !raf) raf = requestAnimationFrame(tick);
  }

  function openDone() {
    document.body.dataset.state = 'open';
    scroller.tabIndex = 0;
    scroller.focus({ preventScroll: true });
    hint.classList.add('show');
    lastScroll = performance.now();
  }
  scroller.addEventListener('scroll', () => {
    lastScroll = performance.now();
    if (scroller.scrollTop > 30) hint.classList.remove('show');
    wake();
  }, { passive: true });
  addEventListener('resize', () => { measure(); if (shown) shown = 'stale'; wake(); });

  /* ---------- Go ---------- */
  measure();
  track.style.height = `${(info.scroll.reduce((sum, s) => sum + s[2], 0) + 1) * 100}%`;
  load();
  wake();
})();
