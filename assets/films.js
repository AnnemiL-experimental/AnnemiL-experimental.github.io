/* ANNEMI — Films
   Everything on films.html (contact sheet + ticket stubs) and the reel preview
   in the Gallery is rendered from this list.
   To add a film, add one entry. Only `title` is required:
     title     English / display title
     zh        Chinese title (optional)
     year      release year
     director
     seen      'YYYY-MM-DD' — the day I watched it (the reel sorts newest first)
     venue     cinema
     img       landscape still (TMDB backdrop URL or a local path under gallery/films/)
     url       page the frame links to
     note      one line of my own
     missed    true if I had the ticket but never made it — stamped MISSED, stub left untorn
     poster    portrait poster (TMDB poster file) — used by the collage wall in the Gallery
*/
(function () {
  'use strict';

  const IMG = 'https://image.tmdb.org/t/p/w780/';
  const TMDB = 'https://www.themoviedb.org/movie/';
  const POSTER = 'https://image.tmdb.org/t/p/w342/';

  const FILMS = [
    { title: 'A Clockwork Orange', zh: '发条橙', year: 1971, director: 'Stanley Kubrick', seen: '2026-12-02', venue: 'Metrograph',
      img: IMG + '3hwKS7e21hzEnXZaOs2FE6e97bc.jpg', url: TMDB + '185-a-clockwork-orange', poster: '4sHeTAp65WrSSuc05nRBKddhBxO.jpg', note: 'Threesome还能这样拍？' },
    { title: 'All of a Sudden', year: 2026, director: 'Ryusuke Hamaguchi', seen: '2026-11-30', venue: 'Film at Lincoln Center',
      img: IMG + 'rQEfTB65F71Y2yIlAzv3GJ3m7Rz.jpg', url: TMDB + '1476614', poster: '8G7NkGFbUzsdngfDTYU3tlgKkVp.jpg', note: '“So who are you actually?” Certainly the best one of my life, yet.' },
    { title: 'Salò, or the 120 Days of Sodom', zh: '索多玛的120天', year: 1975, director: 'Pier Paolo Pasolini', seen: '2026-11-28', venue: 'Metrograph',
      img: IMG + 'agwkvkJTJrpRlheTn1Qe1qEgJh4.jpg', url: TMDB + '5336-salo-o-le-120-giornate-di-sodoma', poster: 'xnaDdiRfZlJaTf6JRc4in40eaeI.jpg', note: 'Very instructive.' },
    { title: 'Taxi Driver', zh: '出租车司机', year: 1976, director: 'Martin Scorsese', seen: '2026-11-27', venue: 'Metrograph',
      img: IMG + '9uddYYTNcLWpzUkl5iw1RUYhLhY.jpg', url: TMDB + '103-taxi-driver', poster: 'ekstpH614fwDX8DUln1a2Opz0N8.jpg', note: '好孤独好荒诞' },
    { title: 'Club Kid', year: 2026, director: 'Jordan Firstman', seen: '2026-11-17', venue: 'Angelika · 35mm',
      img: IMG + '767ZDrZk48YlKM4cmOvdQF9yFHn.jpg', url: TMDB + '1585239-club-kid', poster: 'o1qMU0ZB5XDX8IXJFFu3AkhOqjh.jpg', note: '离婚官司中的好友锐评：感觉看到了十年后的他自己。' },
    { title: 'Blade Runner: The Final Cut', zh: '银翼杀手', year: 1982, director: 'Ridley Scott', seen: '2026-11-11', venue: 'Metrograph',
      img: IMG + 'ttElRvb4c4w4SWUQmMFVJqRMX2Q.jpg', url: TMDB + '78-blade-runner', poster: '63N9uy8nd9j7Eog2axPQ8lbr3Wj.jpg', note: 'All those moments will be lost in time, like tears in rain. Time to die.' },
    { title: 'You Can See Everything', year: 2026, director: 'Nathan Fielder & Lance Oppenheim', seen: '2026-11-06', venue: 'Regal',
      img: IMG + 'fnIcdPVaO4JAzfLhv8OVEqFK6a7.jpg', url: TMDB + '1765072-you-can-see-everything', poster: '1CfIdJEAm3m1bgZ0jgjmZRxiCi5.jpg', note: '好刻奇的互动式的爱的表现形式。' },
    { title: 'Possible Love', year: 2026, director: 'Lee Chang-dong', seen: '2026-10-27', venue: 'Film at Lincoln Center',
      img: IMG + 'k0BY5D4Ya6NHhsvNYMmaabpvUtS.jpg', url: TMDB + '1483525', poster: 'dLz9yHeLw4x4sD0WTSNi7HuK2ke.jpg', note: 'Possible love.' },
    { title: 'Once Upon a Time in the Middle East', zh: '欢迎来龙餐馆', year: 2026, director: 'Wen Muye', seen: '2026-10-10', venue: 'Regal',
      img: IMG + 'x4sR1INMC2cy66mrP2HHF10eju1.jpg', url: TMDB + '1391021', poster: 'uS5RSCYHw9DJFZ0mMLJaPnuKNjA.jpg', note: '主旋律下想发声的四不像。' },
    { title: 'Fatherland', year: 2026, director: 'Paweł Pawlikowski', seen: '2026-10-05', venue: 'NYFF',
      img: IMG + 'zKoBjLggS4v22a9ZiCvmLaZrht7.jpg', url: TMDB + '1437696-fatherland', poster: 'oNejN1l69nBF8LdQwy5FkAQZT44.jpg', note: '管风琴。' },
    { title: 'Primetime', year: 2026, director: 'Lance Oppenheim', seen: '2026-09-29', venue: 'Regal',
      img: IMG + '4E5RVsSUG1A4Adwbqupu5w6kofZ.jpg', url: TMDB + '1375441-primetime', poster: 'lmrulvLbmaejTix1YaMxo1oGhH1.jpg', note: '小罗伯特到底还想抢走谁的工作……' },
    { title: 'A Brighter Summer Day', zh: '牯岭街少年杀人事件', year: 1991, director: 'Edward Yang', seen: '2026-09-16', venue: 'Metrograph',
      img: IMG + 'hypv7bDxzqdhJfEpjRKf1aQbdc.jpg', url: TMDB + '15804', poster: '3l8fOAwiN3N5n3hHnZ51eog7Zu2.jpg', note: '张震好嫩' },
    { title: 'Akira', zh: '阿基拉', year: 1988, director: 'Katsuhiro Otomo', seen: '2026-09-04', venue: 'Regal · 4K',
      img: IMG + 'fK40VGYIm7hmKrLJ26fgPQU0qRG.jpg', url: TMDB + '149-akira', poster: 'neZ0ykEsPqxamsX6o5QNUFILQrz.jpg', note: '我也想当机车少年。' },
    { title: 'Center Stage', zh: '阮玲玉', year: 1991, director: 'Stanley Kwan', seen: '2026-08-25', venue: 'Film Forum',
      img: IMG + 'sZhMWwFYPpgnmhntFeg3jyL7nnR.jpg', url: TMDB + '68004', poster: 'mrRQD7dJzZ39sgwhbsFQ8kK8UjT.jpg', note: '唉。' },
    { title: 'The History of Concrete', year: 2026, director: 'John Wilson', seen: '2026-10-30', venue: 'New Plaza Cinema',
      img: IMG + 'dsyJUsyrl2rBiF0k9RpSKT2YQzL.jpg', url: TMDB + '1596296-the-history-of-concrete', poster: '2GWR1g1VdUNnNpLh6XfAQ6LVfyd.jpg', note: 'Actually the history of love?' },
    { title: 'La Bola Negra', zh: '黑球', year: 2026, director: 'Javier Ambrossi & Javier Calvo', seen: '2026-11-15', venue: 'Angelika',
      img: IMG + 'bDsmYvrzto7xrEwqDpLC3SPhn9A.jpg', url: TMDB + '1422041-la-bola-negra', poster: '7HwFQTMghL6HOvzEnXYUvyuZXeh.jpg', note: '人类真的能承受这样的旋律吗。' },
    { title: 'Ghost in the Shell', zh: '攻壳机动队', year: 1995, director: 'Mamoru Oshii', seen: '2026-09-24', venue: '30th anniversary · 4K',
      img: IMG + 'm1LUdsYnFThcrbvRzlpbsFioEQT.jpg', url: TMDB + '9323-ghost-in-the-shell', poster: '9gC88zYUBARRSThcG93MvW14sqx.jpg', note: '经典。' },
    { title: 'The Odyssey', year: 2026, director: 'Christopher Nolan', seen: '2026-09-15', venue: 'IMAX 70mm', missed: true,
      img: IMG + 'r57L2UBLPKcHdZQYg8tagv9XqK2.jpg', url: TMDB + '1368337-the-odyssey', poster: '5rhTDKUhPYvpdQIijFIs5VoWsON.jpg', note: '买了70mm的票但睡过了至今没去看。' },
    { title: 'Disclosure Day', year: 2026, director: 'Steven Spielberg', seen: '2026-08-10', venue: 'Roxy Cinema',
      img: IMG + 'pW4Ah1A6SgZNQNmf5AgiIYPzFHF.jpg', url: TMDB + '1275779-disclosure-day', poster: 'AnJ8IQJI23hNpYXVNaythu061Ru.jpg', note: 'Inte-resting.' },
    { title: 'In the Mood for Love', zh: '花样年华', year: 2000, director: 'Wong Kar-wai', seen: '2026-08-08', venue: 'Metrograph',
      img: IMG + 'ffQFnAUm2Uu4RU0nijpjPRf9TBT.jpg', url: TMDB + '843-in-the-mood-for-love', poster: '8BgGbbWiLNhPtkMkN0gGTnbtvBv.jpg', note: '满脑子穿着旗袍跳一步之遥不知道为什么……' },
    { title: 'Happy Together', zh: '春光乍泄', year: 1997, director: 'Wong Kar-wai', seen: '2026-08-17', venue: 'Metrograph',
      img: IMG + '2Xkd3WeAx11cHxb4Lr3wnSNDWcd.jpg', url: TMDB + '18329-happy-together', poster: 'kO4KjUkQOfWSBw06Bdl7m6AlEP7.jpg', note: '不如我哋由头嚟过。' },
    { title: 'Teenage Sex and Death at Camp Miasma', year: 2026, director: 'Jane Schoenbrun', seen: '2026-08-23', venue: 'Regal',
      img: IMG + 'c3N1tHx6cKmhbv7Gt8M4cwHWPUZ.jpg', url: TMDB + '1240889-teenage-sex-and-death-at-camp-miasma', poster: 'jcGvB76v8p1sqYXXkBetWASV0uM.jpg', note: '第一次看到如此牛逼的床戏' },
    { title: 'Resident Evil', zh: '生化危机', year: 2026, director: 'Zach Cregger', seen: '2026-09-22', venue: 'Regal',
      img: IMG + 'vqNSvCFknXObgqn7nOFrJVEeGht.jpg', url: TMDB + '1423191-resident-evil', poster: 'gAgWJhUSQWCgtKR8170nMkYlBda.jpg', note: '还能这么拍啊' },
    // Seen at some point; the dates are lost.
    { title: 'The Lighthouse', year: 2019, director: 'Robert Eggers',
      img: IMG + 'sYLzRuEcwSz0L1Z92wQNrETHU9O.jpg', url: TMDB + '503919-the-lighthouse', poster: 'dwXmOYJVM1VIkkSXHY5zYSaLJLC.jpg' },
    { title: 'The Social Network', year: 2010, director: 'David Fincher',
      img: IMG + '1PXwh3nJzgRkkYnqfWInJNypeL4.jpg', url: TMDB + '37799-the-social-network', poster: 'n0ybibhJtQ5icDqTp8eRytcIHJx.jpg' },
    { title: 'The Lord of the Rings: The Fellowship of the Ring', year: 2001, director: 'Peter Jackson',
      img: IMG + 'z51Wzj94hvAIsWfknifKTqKJRwp.jpg', url: TMDB + '120-the-lord-of-the-rings-the-fellowship-of-the-ring', poster: '6oom5QYQ2yQTMJIbnvbkBL9cHo6.jpg' },
    { title: 'The Lord of the Rings: The Two Towers', year: 2002, director: 'Peter Jackson',
      img: IMG + '6G73mNyooWAEQTpckPSnFxFoNmc.jpg', url: TMDB + '121-the-lord-of-the-rings-the-two-towers', poster: '5VTN0pR8gcqV3EPUHHfMGnJYN9L.jpg' },
    { title: 'The Lord of the Rings: The Return of the King', year: 2003, director: 'Peter Jackson',
      img: IMG + 'ctiw6FZK4N36LmkjSklWEbuvlq9.jpg', url: TMDB + '122-the-lord-of-the-rings-the-return-of-the-king', poster: 'rCzpDGLbOoPwLjy3OAm5NUPOTrC.jpg' },
    { title: 'The Hobbit: An Unexpected Journey', year: 2012, director: 'Peter Jackson',
      img: IMG + 'e9XpCB9XoTSvek6O7PNvJMhSlIK.jpg', url: TMDB + '49051-the-hobbit-an-unexpected-journey', poster: 'yHA9Fc37VmpUA5UncTxxo3rTGVA.jpg' },
    { title: 'The Hobbit: The Desolation of Smaug', year: 2013, director: 'Peter Jackson',
      img: IMG + '5ZYxL6k4ZHrEmrFvmY4HZVzerxG.jpg', url: TMDB + '57158-the-hobbit-the-desolation-of-smaug', poster: 'xQYiXsheRCDBA39DOrmaw1aSpbk.jpg' },
    { title: 'The Hobbit: The Battle of the Five Armies', year: 2014, director: 'Peter Jackson',
      img: IMG + '3UbaCMmqOd7mca4Y5DOzY2ZVTyX.jpg', url: TMDB + '122917-the-hobbit-the-battle-of-the-five-armies', poster: 'xT98tLqatZPQApyRmlPL12LtiWp.jpg' },
  ];

  const el = (tag, cls, text) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  };
  const MONTHS = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC'];
  const parts = (iso) => /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || '');
  const stamp = (iso) => {
    const m = parts(iso);
    return m ? `${+m[3]} ${MONTHS[+m[2] - 1]} ${m[1]}` : '';
  };
  const fullName = (f) => (f.zh ? `${f.zh} · ${f.title}` : f.title);

  // Newest first; films without a date go to the end.
  const films = FILMS.slice().sort((a, b) => (b.seen || '').localeCompare(a.seen || ''));

  // One frame of film: the still, then the edge print (title · year / date — venue).
  // `sayBelow` prints my note under the frame instead of hiding it in the hover bar.
  function frame(f, sayBelow) {
    const li = el('li', 'reel-frame');
    const name = fullName(f);

    const still = el(f.url ? 'a' : 'div', 'reel-still');
    if (f.url) { still.href = f.url; still.target = '_blank'; still.rel = 'noopener'; }
    else still.tabIndex = 0;
    still.setAttribute('aria-label', [name, f.year, f.director && `directed by ${f.director}`].filter(Boolean).join(', '));

    still.append(el('span', 'reel-card', f.zh || f.title));
    if (f.img) {
      const img = el('img');
      img.src = f.img; img.alt = ''; img.loading = 'lazy'; img.decoding = 'async';
      img.addEventListener('error', () => img.remove());   // fall back to the title card
      still.append(img);
    }
    const hoverNote = sayBelow ? '' : f.note;
    if (f.director || hoverNote) {
      const info = el('span', 'reel-info');
      if (f.director) info.append(el('span', 'reel-dir', `dir. ${f.director}`));
      if (hoverNote) info.append(el('span', 'reel-say', hoverNote));
      info.querySelectorAll('span').forEach((s) => { s.style.display = 'block'; });
      still.append(info);
    }

    if (f.missed) { li.classList.add('is-missed'); still.append(el('span', 'reel-missed', 'Missed')); }

    const edge = el('div', 'reel-edge');
    const title = el('span', 'reel-title', name);
    if (f.year) title.append(el('span', 'yr', String(f.year)));
    edge.append(title);
    const seen = [stamp(f.seen), f.venue].filter(Boolean).join(' — ');
    edge.append(el('span', 'reel-seen', seen || ' '));

    if (sayBelow) {
      const piece = el('div', 'strip-piece');
      piece.append(still, edge);
      li.append(piece, el('p', 'sheet-say', f.note || ''));
    } else {
      li.append(still, edge);
    }
    return li;
  }

  // ─── Gallery preview / single reel ───
  const reel = document.getElementById('reel');
  if (reel) {
    const limit = +reel.dataset.limit || films.length;
    films.slice(0, limit).forEach((f) => reel.append(frame(f, false)));
  }

  // ─── Gallery: poster collage (every poster opens the films page) ───
  const posters = document.getElementById('posters');
  if (posters) {
    films.forEach((f) => {
      const li = el('li', 'poster');
      const a = el('a', 'poster-sheet');
      a.href = posters.dataset.href || 'films.html';
      a.setAttribute('aria-label', [fullName(f), stamp(f.seen), f.venue].filter(Boolean).join(', '));
      // Poster wall shows the English title; the Chinese title stays on films.html.
      a.append(el('span', 'poster-card', f.title));
      if (f.poster) {
        const img = el('img');
        img.src = POSTER + f.poster; img.alt = ''; img.loading = 'lazy'; img.decoding = 'async';
        img.addEventListener('error', () => img.remove());
        a.append(img);
      }
      if (f.missed) a.append(el('span', 'reel-missed', 'Missed'));
      a.append(el('span', 'poster-tag', [f.title, stamp(f.seen)].filter(Boolean).join(' · ')));
      li.append(a);
      posters.append(li);
    });
  }

  // ─── Contact sheet: one strip per month ───
  const sheet = document.getElementById('sheet');
  if (sheet) {
    const groups = new Map();
    films.forEach((f) => {
      const key = (f.seen || '').slice(0, 7);
      if (!groups.has(key)) groups.set(key, []);
      groups.get(key).push(f);
    });
    groups.forEach((list, key) => {
      const row = el('div', 'sheet-row');
      const label = el('header', 'sheet-month');
      const m = /^(\d{4})-(\d{2})$/.exec(key);
      label.append(el('h2', 'sheet-mon', m ? MONTHS[+m[2] - 1] : 'N/D'));
      label.append(el('p', 'sheet-count', `${m ? m[1] : 'undated'} · ${list.length} ${list.length === 1 ? 'film' : 'films'}`));
      const track = el('ol', 'sheet-track');
      list.forEach((f) => track.append(frame(f, true)));
      row.append(label, track);
      sheet.append(row);
    });
  }

  // ─── Ticket stubs ───
  const wall = document.getElementById('stubs');
  if (wall) {
    const INKS = ['#FF2E88', '#00B4EE', '#FFE600', '#FF7A1A', '#B58CFF', '#3DDC97', '#F3F1EA'];
    const houses = new Map();
    films.forEach((f, i) => {
      // 'Angelika · 35mm' → house 'Angelika', format '35mm'
      const [house, format] = (f.venue || '').split(' · ');
      const key = house || '—';
      if (!houses.has(key)) houses.set(key, INKS[houses.size % INKS.length]);

      const li = el('li', 'stub');
      li.style.setProperty('--tk', houses.get(key));

      const band = el('div', 'stub-band');
      band.append(el('span', 'stub-house', house || 'Somewhere'));
      band.append(el('span', 'stub-admit', format ? `Admit one · ${format}` : 'Admit one'));

      const main = el('div', 'stub-main');
      const title = el(f.url ? 'a' : 'span', 'stub-title', f.zh || f.title);
      if (f.url) { title.href = f.url; title.target = '_blank'; title.rel = 'noopener'; }
      main.append(title);
      main.append(el('p', 'stub-sub', [f.zh ? f.title : '', f.year, f.director && `dir. ${f.director}`].filter(Boolean).join(' · ')));
      if (f.note) main.append(el('p', 'stub-say', f.note));

      const tear = el('div', 'stub-tear');
      const when = el('div', 'stub-when');
      const d = parts(f.seen);
      when.append(el('span', 'stub-day', d ? d[3] : '??'));
      when.append(el('span', 'stub-my', d ? `${MONTHS[+d[2] - 1]} ${d[1]}` : 'date lost'));
      const bar = el('span', 'stub-bar'); bar.setAttribute('aria-hidden', 'true');
      tear.append(when, bar, el('span', 'stub-no', `No. ${String(films.length - i).padStart(3, '0')}`));

      if (f.missed) { li.classList.add('is-unused'); li.append(el('span', 'stub-unused', 'Unused')); }
      li.append(band, main, tear);
      wall.append(li);
    });
  }

  // ─── View switch (contact sheet ⇄ ticket stubs) ───
  const tabs = document.querySelectorAll('[data-films-view]');
  if (tabs.length && sheet && wall) {
    const show = (view) => {
      const stubs = view === 'stubs';
      sheet.hidden = stubs; wall.hidden = !stubs;
      tabs.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.filmsView === (stubs ? 'stubs' : 'sheet'))));
    };
    tabs.forEach((b) => b.addEventListener('click', () => {
      show(b.dataset.filmsView);
      history.replaceState(null, '', b.dataset.filmsView === 'stubs' ? '#stubs' : location.pathname);
    }));
    show(location.hash === '#stubs' ? 'stubs' : 'sheet');
  }
})();
