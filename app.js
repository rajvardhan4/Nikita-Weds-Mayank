/* The film is a list of still pictures. Tapping the gate plays the first few
   (doors opening); after that the scroll position decides which one is shown. */
(async () => {
  const $ = (s) => document.querySelector(s);
  const film = $('.film').getContext('2d');
  const backdrop = $('.backdrop').getContext('2d');
  const scroller = $('.scroller');
  const track = $('.track');
  const song = $('audio');
  const soundBtn = $('.sound');
  const hint = $('.hint');
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Soft backdrop straight away, from the poster.
  const poster = $('.poster');
  poster.decode().then(() => { if (shown < 0) backdrop.drawImage(poster, 0, 0, 27, 48); }).catch(() => {});

  let shown = -1;            // what is on the canvas now
  let pos = 0;               // current place in the film, in frames
  let info = null;           // media/manifest.json
  let tapped = false;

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
    $('.gate .label').textContent = 'Opening…';
    wake();
  });

  /* ---------- Loading ---------- */
  const blobs = [];
  async function loadPack(pack) {
    const res = await fetch(pack.src);
    if (!res.ok) throw new Error(`${pack.src}: ${res.status}`);
    let k = 0, have = 0, parts = [];
    const take = (chunk) => {
      parts.push(chunk);
      have += chunk.length;
      while (k < pack.items.length && have >= pack.items[k][1]) {
        const all = new Uint8Array(have);
        let at = 0;
        for (const p of parts) { all.set(p, at); at += p.length; }
        let used = 0;
        while (k < pack.items.length && have - used >= pack.items[k][1]) {
          const [frame, size] = pack.items[k++];
          blobs[frame] = new Blob([all.subarray(used, used + size)], { type: 'image/webp' });
          used += size;
        }
        parts = [all.subarray(used)];
        have -= used;
        wake();
      }
    };
    if (res.body) {
      const reader = res.body.getReader();
      for (let r; !(r = await reader.read()).done;) take(r.value);
    } else {
      take(new Uint8Array(await res.arrayBuffer()));
    }
    if (k < pack.items.length) throw new Error(`${pack.src}: cut short`);
  }
  async function loadPackWithRetry(pack) {
    for (let wait = 1000; ; wait = Math.min(wait * 2, 15000)) {
      try { return await loadPack(pack); }
      catch { await new Promise((r) => setTimeout(r, wait)); }
    }
  }

  /* ---------- Decoding: only the pictures around the current one ---------- */
  const AHEAD = 7, KEEP = 10;
  const ready = new Map();
  const busy = new Set();
  function decode(blob) {
    if (window.createImageBitmap) return createImageBitmap(blob);
    const img = new Image();
    img.src = URL.createObjectURL(blob);
    return img.decode().then(() => { URL.revokeObjectURL(img.src); return img; });
  }
  function fill(target) {
    for (const [i, pic] of ready) {
      if (Math.abs(i - pos) > KEEP && Math.abs(i - target) > KEEP) {
        pic.close?.();
        ready.delete(i);
      }
    }
    const here = Math.round(pos), way = target >= pos ? 1 : -1;
    const order = [here, here + way];
    if (Math.abs(target - pos) > 3) order.push(Math.round(target));
    for (let d = 2; d <= AHEAD; d++) order.push(here + d * way);
    order.push(here - way, here - 2 * way);
    if (!blobs[here]) order.unshift(nearest(here, blobs));
    for (const i of order) {
      if (busy.size >= 4) return;
      if (!blobs[i] || ready.has(i) || busy.has(i)) continue;
      busy.add(i);
      decode(blobs[i]).then((pic) => ready.set(i, pic), () => { blobs[i] = undefined; })
        .finally(() => { busy.delete(i); wake(); });
    }
  }
  function nearest(i, list) {
    for (let d = 0; d < info.times.length; d++) {
      if (list[i - d]) return i - d;
      if (list[i + d]) return i + d;
    }
    return -1;
  }

  /* ---------- Drawing ---------- */
  function draw() {
    // The closest ready pictures on either side of where we are, blended.
    const REACH = 8;
    let a = Math.floor(pos), b = Math.ceil(pos);
    while (a > pos - REACH && !ready.has(a)) a--;
    while (b < pos + REACH && !ready.has(b)) b++;
    if (!ready.has(a)) a = b;
    if (!ready.has(b)) b = a;
    if (!ready.has(a)) return;
    const mix = a === b ? 0 : (pos - a) / (b - a);
    const key = a + mix * (b - a) + b / 1e4;
    if (key === shown) return;
    shown = key;
    film.globalAlpha = 1;
    film.drawImage(ready.get(a), 0, 0, info.w, info.h);
    if (mix > 0.01) {
      film.globalAlpha = mix;
      film.drawImage(ready.get(b), 0, 0, info.w, info.h);
    }
    backdrop.drawImage(film.canvas, 0, 0, 27, 48);
  }

  /* ---------- Scroll position -> frame ---------- */
  let length = 0;            // total scroll length, in screen heights
  function frameAt(time) {
    const t = info.times;
    let lo = 0, hi = t.length - 1;
    if (time >= t[hi]) return hi;
    while (hi - lo > 1) { const m = (lo + hi) >> 1; t[m] <= time ? lo = m : hi = m; }
    return lo + (time - t[lo]) / (t[hi] - t[lo]);
  }
  function scrollTarget() {
    const max = scroller.scrollHeight - scroller.clientHeight;
    let at = max > 0 ? Math.min(1, Math.max(0, scroller.scrollTop / max)) * length : 0;
    for (const [from, to, span] of info.scroll) {
      if (at <= span) return Math.max(info.gate, frameAt(from + (to - from) * at / span));
      at -= span;
    }
    return info.times.length - 1;
  }

  /* ---------- Main loop: runs only while something is changing ---------- */
  let raf = 0, before = 0, clock = 0, lastScroll = 0;
  function wake() {
    if (!raf && info) { before = performance.now(); raf = requestAnimationFrame(tick); }
  }
  function tick(now) {
    raf = 0;
    const dt = Math.min(now - before, 100);
    before = now;
    const state = document.body.dataset.state;
    let target = pos, more = false;

    if (state === 'waiting') {
      // The last gate picture closes the first quick pass, so from here it can play through.
      if (calm && blobs[info.gate]) { pos = info.gate; openDone(); }
      else if (blobs[info.gate] && ready.has(0)) document.body.dataset.state = 'opening';
      more = Boolean(blobs[info.gate]);
    } else if (state === 'opening') {
      // Plays in real time, but never past a picture that is not ready yet.
      let next = Math.floor(pos) + 1;
      while (next < pos + 5 && !ready.has(next)) next++;
      if (ready.has(next)) {
        clock += dt / 1000;
        pos = Math.min(frameAt(info.times[0] + clock), next, info.gate);
        clock = Math.min(clock, timeOf(pos) - info.times[0] + 0.05);
      }
      target = info.gate;
      more = true;
      if (pos >= info.gate) openDone();
    } else if (state === 'open') {
      target = scrollTarget();
      const clean = nearest(Math.round(target), blobs);
      if (now - lastScroll > 140 || Math.abs(clean - target) > 6) target = clean;   // rest on a real picture
      const gap = target - pos;
      pos = Math.abs(gap) < 0.01 ? target : pos + gap * (1 - Math.exp(-dt / 90));
      more = pos !== target || now - lastScroll <= 160;
    }
    fill(target);
    draw();
    if (more) again(now);
  }
  function again(now) { before = now; if (!raf) raf = requestAnimationFrame(tick); }
  function timeOf(p) {
    const t = info.times, i = Math.floor(p);
    return i + 1 < t.length ? t[i] + (t[i + 1] - t[i]) * (p - i) : t[i];
  }

  function openDone() {
    document.body.dataset.state = 'open';
    scroller.tabIndex = 0;
    scroller.focus({ preventScroll: true });
    hint.classList.add('show');
    wake();
  }
  scroller.addEventListener('scroll', () => {
    lastScroll = performance.now();
    if (scroller.scrollTop > 30) hint.classList.remove('show');
    wake();
  }, { passive: true });
  addEventListener('resize', () => wake());

  /* ---------- Go ---------- */
  for (let wait = 1000; !info; wait = Math.min(wait * 2, 15000)) {
    try {
      const res = await fetch('media/manifest.json');
      if (!res.ok) throw new Error(res.status);
      info = await res.json();
    } catch { await new Promise((r) => setTimeout(r, wait)); }
  }
  length = info.scroll.reduce((sum, s) => sum + s[2], 0);
  track.style.height = `${(length + 1) * 100}%`;
  wake();

  const [gate, preview, ...scenes] = info.packs;
  await loadPackWithRetry(gate);
  await loadPackWithRetry(preview);
  for (const s of scenes) await loadPackWithRetry(s);
})();
