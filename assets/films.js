/* ANNEMI — Films
   Everything on films.html (contact sheet + ticket stubs) and the reel preview
   in the Gallery is rendered from this list.
   To add a film, add one entry. Only `title` is required:
     title     original title (Chinese films in simplified Chinese)
     zh        a second, Chinese title shown first (optional; not used at the moment)
     year      release year
     director
     seen      'YYYY-MM-DD' — the day I watched it (the reel sorts newest first);
               'YYYY-MM' or 'YYYY' alone when only the month or year is remembered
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
    { title: '千禧曼波', year: 2001, director: 'Hou Hsiao-hsien', seen: '2026-12-27', venue: 'Metrograph',
      img: IMG + 'k603HQRxzlSnYAtyz9wNZndaAzg.jpg', url: TMDB + '11553', poster: 'wSc6tOp1yoAFbZqxG5XVGHcFvRN.jpg', note: '配乐真牛逼啊' },
    { title: 'Elsinore', year: 2026, director: 'Simon Stone', seen: '2026-12-22', venue: 'Village East by Angelika',
      img: IMG + 'AlUUcnCiPbZUcAKoiS7GyXN7y6Z.jpg', url: TMDB + '1599230-elsinore', poster: 'kohUtEueIVyDXC30MaOdi36aAwn.jpg', note: 'Remember me. --Ian' },
    { title: 'We Are Human Film Festival', year: 2026, seen: '2026-12-17', venue: 'Lycée Français de New York',
      url: 'https://culturalcenter.lfny.org/event/we-are-human-festival/' },
    { title: 'A Clockwork Orange', year: 1971, director: 'Stanley Kubrick', seen: '2026-12-02', venue: 'Metrograph',
      img: IMG + '3hwKS7e21hzEnXZaOs2FE6e97bc.jpg', url: TMDB + '185-a-clockwork-orange', poster: '4sHeTAp65WrSSuc05nRBKddhBxO.jpg', note: 'Threesome还能这样拍？' },
    { title: '急に具合が悪くなる', year: 2026, director: 'Ryusuke Hamaguchi', seen: '2026-11-30', venue: 'Film at Lincoln Center',
      img: IMG + 'rQEfTB65F71Y2yIlAzv3GJ3m7Rz.jpg', url: TMDB + '1476614', poster: '8G7NkGFbUzsdngfDTYU3tlgKkVp.jpg', note: '“So who are you actually?” Certainly the best one of my life, yet.' },
    { title: 'Salò o le 120 giornate di Sodoma', year: 1975, director: 'Pier Paolo Pasolini', seen: '2026-11-28', venue: 'Metrograph',
      img: IMG + 'agwkvkJTJrpRlheTn1Qe1qEgJh4.jpg', url: TMDB + '5336-salo-o-le-120-giornate-di-sodoma', poster: 'xnaDdiRfZlJaTf6JRc4in40eaeI.jpg', note: 'Very instructive.' },
    { title: 'Taxi Driver', year: 1976, director: 'Martin Scorsese', seen: '2026-11-27', venue: 'Metrograph',
      img: IMG + '9uddYYTNcLWpzUkl5iw1RUYhLhY.jpg', url: TMDB + '103-taxi-driver', poster: 'ekstpH614fwDX8DUln1a2Opz0N8.jpg', note: '好孤独好荒诞' },
    { title: 'Club Kid', year: 2026, director: 'Jordan Firstman', seen: '2026-11-17', venue: 'Angelika New York · 35mm',
      img: IMG + '767ZDrZk48YlKM4cmOvdQF9yFHn.jpg', url: TMDB + '1585239-club-kid', poster: 'o1qMU0ZB5XDX8IXJFFu3AkhOqjh.jpg', note: '离婚官司中的好友锐评：感觉看到了十年后的他自己。' },
    { title: 'Blade Runner: The Final Cut', year: 1982, director: 'Ridley Scott', seen: '2026-11-11', venue: 'Metrograph',
      img: IMG + 'ttElRvb4c4w4SWUQmMFVJqRMX2Q.jpg', url: TMDB + '78-blade-runner', poster: '63N9uy8nd9j7Eog2axPQ8lbr3Wj.jpg', note: 'All those moments will be lost in time, like tears in rain. Time to die.' },
    { title: 'You Can See Everything', year: 2026, director: 'Nathan Fielder & Lance Oppenheim', seen: '2026-11-06', venue: 'Regal',
      img: IMG + 'fnIcdPVaO4JAzfLhv8OVEqFK6a7.jpg', url: TMDB + '1765072-you-can-see-everything', poster: '1CfIdJEAm3m1bgZ0jgjmZRxiCi5.jpg', note: '好刻奇的互动式的爱的表现形式。' },
    { title: '가능한 사랑', year: 2026, director: 'Lee Chang-dong', seen: '2026-10-27', venue: 'Film at Lincoln Center',
      img: IMG + 'k0BY5D4Ya6NHhsvNYMmaabpvUtS.jpg', url: TMDB + '1483525', poster: 'dLz9yHeLw4x4sD0WTSNi7HuK2ke.jpg', note: 'Possible love.' },
    { title: '欢迎来龙餐馆', year: 2026, director: 'Wen Muye', seen: '2026-10-10', venue: 'Regal',
      img: IMG + 'x4sR1INMC2cy66mrP2HHF10eju1.jpg', url: TMDB + '1391021', poster: 'uS5RSCYHw9DJFZ0mMLJaPnuKNjA.jpg', note: '主旋律下想发声的四不像。' },
    { title: 'Fatherland', year: 2026, director: 'Paweł Pawlikowski', seen: '2026-10-05', venue: 'NYFF',
      img: IMG + 'zKoBjLggS4v22a9ZiCvmLaZrht7.jpg', url: TMDB + '1437696-fatherland', poster: 'oNejN1l69nBF8LdQwy5FkAQZT44.jpg', note: '管风琴。' },
    { title: 'Primetime', year: 2026, director: 'Lance Oppenheim', seen: '2026-09-29', venue: 'Regal',
      img: IMG + '4E5RVsSUG1A4Adwbqupu5w6kofZ.jpg', url: TMDB + '1375441-primetime', poster: 'lmrulvLbmaejTix1YaMxo1oGhH1.jpg', note: '小罗伯特到底还想抢走谁的工作……' },
    { title: '牯岭街少年杀人事件', year: 1991, director: 'Edward Yang', seen: '2026-09-16', venue: 'Metrograph',
      img: IMG + 'hypv7bDxzqdhJfEpjRKf1aQbdc.jpg', url: TMDB + '15804', poster: '3l8fOAwiN3N5n3hHnZ51eog7Zu2.jpg', note: '张震好嫩' },
    { title: 'AKIRA', year: 1988, director: 'Katsuhiro Otomo', seen: '2026-09-04', venue: 'Regal · 4K',
      img: IMG + 'fK40VGYIm7hmKrLJ26fgPQU0qRG.jpg', url: TMDB + '149-akira', poster: 'neZ0ykEsPqxamsX6o5QNUFILQrz.jpg', note: '我也想当机车少年。' },
    { title: '阮玲玉', year: 1991, director: 'Stanley Kwan', seen: '2026-08-25', venue: 'Film Forum',
      img: IMG + 'sZhMWwFYPpgnmhntFeg3jyL7nnR.jpg', url: TMDB + '68004', poster: 'mrRQD7dJzZ39sgwhbsFQ8kK8UjT.jpg', note: '唉。' },
    { title: 'The History of Concrete', year: 2026, director: 'John Wilson', seen: '2026-10-30', venue: 'New Plaza Cinema',
      img: IMG + 'dsyJUsyrl2rBiF0k9RpSKT2YQzL.jpg', url: TMDB + '1596296-the-history-of-concrete', poster: '2GWR1g1VdUNnNpLh6XfAQ6LVfyd.jpg', note: 'Actually the history of love?' },
    { title: 'La bola negra', year: 2026, director: 'Javier Ambrossi & Javier Calvo', seen: '2026-11-15', venue: 'Angelika New York',
      img: IMG + 'bDsmYvrzto7xrEwqDpLC3SPhn9A.jpg', url: TMDB + '1422041-la-bola-negra', poster: '7HwFQTMghL6HOvzEnXYUvyuZXeh.jpg', note: '人类真的能承受这样的旋律吗。' },
    { title: 'GHOST IN THE SHELL / 攻殻機動隊', year: 1995, director: 'Mamoru Oshii', seen: '2026-09-24', venue: '30th anniversary · 4K',
      img: IMG + 'm1LUdsYnFThcrbvRzlpbsFioEQT.jpg', url: TMDB + '9323-ghost-in-the-shell', poster: '9gC88zYUBARRSThcG93MvW14sqx.jpg', note: '经典。' },
    { title: 'The Odyssey', year: 2026, director: 'Christopher Nolan', seen: '2026-09-15', venue: 'IMAX 70mm', missed: true,
      img: IMG + 'r57L2UBLPKcHdZQYg8tagv9XqK2.jpg', url: TMDB + '1368337-the-odyssey', poster: '5rhTDKUhPYvpdQIijFIs5VoWsON.jpg', note: '买了70mm的票但睡过了至今没去看。' },
    { title: 'Disclosure Day', year: 2026, director: 'Steven Spielberg', seen: '2026-08-10', venue: 'Roxy Cinema',
      img: IMG + 'pW4Ah1A6SgZNQNmf5AgiIYPzFHF.jpg', url: TMDB + '1275779-disclosure-day', poster: 'AnJ8IQJI23hNpYXVNaythu061Ru.jpg', note: 'Inte-resting.' },
    { title: '花样年华', year: 2000, director: 'Wong Kar-wai', seen: '2026-08-08', venue: 'Metrograph',
      img: IMG + 'ffQFnAUm2Uu4RU0nijpjPRf9TBT.jpg', url: TMDB + '843-in-the-mood-for-love', poster: '8BgGbbWiLNhPtkMkN0gGTnbtvBv.jpg', note: '满脑子穿着旗袍跳一步之遥不知道为什么……' },
    { title: '春光乍泄', year: 1997, director: 'Wong Kar-wai', seen: '2026-08-17', venue: 'Metrograph',
      img: IMG + '2Xkd3WeAx11cHxb4Lr3wnSNDWcd.jpg', url: TMDB + '18329-happy-together', poster: 'kO4KjUkQOfWSBw06Bdl7m6AlEP7.jpg', note: '不如我哋由头嚟过。' },
    { title: 'Teenage Sex and Death at Camp Miasma', year: 2026, director: 'Jane Schoenbrun', seen: '2026-08-23', venue: 'Regal',
      img: IMG + 'c3N1tHx6cKmhbv7Gt8M4cwHWPUZ.jpg', url: TMDB + '1240889-teenage-sex-and-death-at-camp-miasma', poster: 'jcGvB76v8p1sqYXXkBetWASV0uM.jpg', note: '第一次看到如此牛逼的床戏' },
    { title: 'Resident Evil', year: 2026, director: 'Zach Cregger', seen: '2026-09-22', venue: 'Regal',
      img: IMG + 'vqNSvCFknXObgqn7nOFrJVEeGht.jpg', url: TMDB + '1423191-resident-evil', poster: 'gAgWJhUSQWCgtKR8170nMkYlBda.jpg', note: '还能这么拍啊' },
    // 2021–2025 — gathered from old Moments posts; the notes are lines from those posts.
    { title: 'The Devil Wears Prada 2', year: 2026, director: 'David Frankel', seen: '2026-05-01',
      img: IMG + 'dRoFlUbH1l51ACmx5oPCI3jfvZq.jpg', url: TMDB + '1314481-the-devil-wears-prada-2', poster: 'fCAURTUx3YfsJ8k9I0UamjSILiR.jpg' },
    { title: 'Fight Club', year: 1999, director: 'David Fincher', seen: '2026-04-26', venue: '4K',
      img: IMG + 'c6OLXfKAk5BKeR6broC8pYiCquX.jpg', url: TMDB + '550-fight-club', poster: 'jSziioSwPVrOy9Yow3XhWIBDjq1.jpg' },
    { title: 'Project Hail Mary', year: 2026, director: 'Phil Lord & Christopher Miller', seen: '2026',
      img: IMG + 'x8b8YeTtLk7uLgUQmxJzpwEU2Ux.jpg', url: TMDB + '687163-project-hail-mary', poster: 'kWZ7RkvFqxjgmSzveIF4NwOG9qW.jpg' },
    { title: 'Mercy', year: 2026, director: 'Timur Bekmambetov', seen: '2026-02-05',
      img: IMG + 'gIClklFGYBe0uiOoiP2vtocJbss.jpg', url: TMDB + '1236153-mercy', poster: 'pyok1kZJCfyuFapYXzHcy7BLlQa.jpg' },
    { title: 'Marty Supreme', year: 2025, director: 'Josh Safdie', seen: '2026-01-19',
      img: IMG + 'qKWDHofjMHPSEOTLaixkC9ZmjTT.jpg', url: TMDB + '1317288-marty-supreme', poster: 'lYWEXbQgRTR4ZQleSXAgRbxAjvq.jpg' },
    { title: '狂野时代', year: 2025, director: 'Bi Gan', seen: '2025-12-13', venue: "Laemmle's Royal Theatre",
      img: IMG + 'gry8VX2ssomFFv0ogcmlv3ZGUWd.jpg', url: TMDB + '878608', poster: 'n4YEPanrb976XfPKjSsHaIrlSt9.jpg' },
    { title: 'Bugonia', year: 2025, director: 'Yorgos Lanthimos', seen: '2025-11-14',
      img: IMG + 'tN3pTxkQoP96wtaEahYuRVdUWb2.jpg', url: TMDB + '701387-bugonia', poster: 'rSdOua3wKMEaFWDcKAYWRjXQWOt.jpg' },
    { title: 'Frankenstein', year: 2025, director: 'Guillermo del Toro', seen: '2025-11-02',
      img: IMG + 'hpXBJxLD2SEf8l2CspmSeiHrBKX.jpg', url: TMDB + '1062722-frankenstein', poster: 'g4JtvGlQO7DByTI6frUobqvSL3R.jpg', note: '艺术品' },
    { title: 'Blue Moon', year: 2025, director: 'Richard Linklater', seen: '2025-10-24', venue: 'AMC',
      img: IMG + '28PLbMHktbX8TnuEWSiTrRbI4p8.jpg', url: TMDB + '1299655-blue-moon', poster: 'dVU7SNc6dgStTVdtbPLQncWxsyZ.jpg', note: '伊桑霍克这个造型都不让人讨厌真的是牛逼' },
    { title: 'The Roses', year: 2025, director: 'Jay Roach', seen: '2025-10-21',
      img: IMG + '3CPQc1pgYu0iWr1UNk2nwy2ylDE.jpg', url: TMDB + '1267905-the-roses', poster: '99O8HLHklXGzvF2TqiRqr7WddzT.jpg', note: '吗的笑得快死过去了才想起来不应该笑这么大力' },
    { title: 'The Life of Chuck', year: 2024, director: 'Mike Flanagan', seen: '2025-10-20',
      img: IMG + '1SgD8XMa6dDSBKbPU4TDe2cmfGK.jpg', url: TMDB + '842924-the-life-of-chuck', poster: 'reMosvnsgjXk1fU40KYx5vKjzGS.jpg', note: '怪浪漫的' },
    { title: 'A Complete Unknown', year: 2024, director: 'James Mangold', seen: '2025-01-25',
      img: IMG + 'otugS74HEHdca4aTCtt8HtXvPYV.jpg', url: TMDB + '661539-a-complete-unknown', poster: 'llWl3GtNoXosbvYboelmoT459NM.jpg', note: '印象最深刻的镜头是甜茶努嘴去够口琴，嘴唇微张，有种湿漉漉的性感。' },
    { title: 'The Brutalist', year: 2024, director: 'Brady Corbet', seen: '2025-01-23',
      img: IMG + 'hmZnqijPaaACjenDkrbWcCmcADI.jpg', url: TMDB + '549509-the-brutalist', poster: 'vP7Yd6couiAaw9jgMd5cjMRj3hQ.jpg' },
    { title: 'Interstellar', year: 2014, director: 'Christopher Nolan', seen: '2024-12-18',
      img: IMG + '8sNiAPPYU14PUepFNeSNGUTiHW.jpg', url: TMDB + '157336-interstellar', poster: 'yQvGrMoipbRoddT0ZR8tPoR7NfX.jpg', note: '小时候光觉得超立方好牛逼，现在觉得这个故事特别特别特别孤独。' },
    { title: 'Terrifier 3', year: 2024, director: 'Damien Leone', seen: '2024-10-14',
      img: IMG + '18TSJF1WLA4CkymvVUcKDBwUJ9F.jpg', url: TMDB + '1034541-terrifier-3', poster: 'ju10W5gl3PPK3b7TjEmVOZap51I.jpg', note: '陈某说我一边喝羽衣甘蓝生姜菠菜汁一边要在晚上十点去看杀人魔电影的行为非常反社会，我说我觉得我非常健康。' },
    { title: 'Beetlejuice Beetlejuice', year: 2024, director: 'Tim Burton', seen: '2024-09-09',
      img: IMG + 'A1dZ6faTjg0e6HYftBmEKujuXGQ.jpg', url: TMDB + '917496-beetlejuice-beetlejuice', poster: 'kKgQzkUCnQmeTPkyIwHly2t6ZFI.jpg', note: '那他妈可是莫妮卡贝鲁奇！' },
    { title: '宇宙探索编辑部', year: 2023, director: 'Kong Dashan', seen: '2024-06',
      img: IMG + 'A8vw3lIdgXj79p0AuXs5miH54B6.jpg', url: TMDB + '851977', poster: 'fNob8lLujDY06LRhBO2wWNvXZUj.jpg', note: '我也不理解，我也不原谅。' },
    { title: 'Love Actually', year: 2003, director: 'Richard Curtis', seen: '2022-04-03',
      img: IMG + 'xUWf5xX0AnZgAnYXAMk03zTbsef.jpg', url: TMDB + '508-love-actually', poster: '7QPeVsr9rcFU9Gl90yg0gTOTpVv.jpg', note: '今天也很开心，晚安世界。' },
    { title: 'Love Letter', year: 1995, director: 'Shunji Iwai', seen: '2021-05-28',
      img: IMG + 'j0H799tVVLesjskDbL5FKcV5Nfr.jpg', url: TMDB + '47002-love-letter', poster: 'ux1pNQKM3MP2mdOENEXf41UU08b.jpg', note: '你好吗？我很好。' },
    { title: 'Merry Christmas, Mr. Lawrence', year: 1983, director: 'Nagisa Oshima', seen: '2025-12-22',
      img: IMG + '6NaWU3u3OwHMcEyNOLrXhFYr7Th.jpg', url: TMDB + '11948', poster: 'sKeZzN7sXPLRe5rRlOuoXsh1qPA.jpg', note: '某种程度上来说Celliers算不算是因为吻了Yanoi才被处死的……' },
    { title: '宇宙探索编辑部', year: 2023, director: 'Kong Dashan', seen: '2025-10-29',
      img: IMG + 'A8vw3lIdgXj79p0AuXs5miH54B6.jpg', url: TMDB + '851977', poster: 'fNob8lLujDY06LRhBO2wWNvXZUj.jpg' },
    { title: 'A torinói ló', year: 2011, director: 'Béla Tarr & Ágnes Hranitzky', seen: '2025',
      img: IMG + 'eMgNa5dbU34qyF0KA9DMA4TrEzn.jpg', url: TMDB + '81401-a-torinoi-lo', poster: '2kSElneXSKmMsGL55k0CbPGqLbu.jpg' },
    { title: 'Fantastic Beasts: The Secrets of Dumbledore', year: 2022, director: 'David Yates', seen: '2022-04',
      img: IMG + 'zGLHX92Gk96O1DJvLil7ObJTbaL.jpg', url: TMDB + '338953-fantastic-beasts-the-secrets-of-dumbledore', poster: '3c5GNLB4yRSLBby0trHoA1DSQxQ.jpg', note: '我說好那我獨自衝鋒。' },
    { title: 'Escape Room: Tournament of Champions', year: 2021, director: 'Adam Robitel', seen: '2022-04',
      img: IMG + 'kiqHtUr8ohIxwu60rs8G9FFMhNF.jpg', url: TMDB + '585216-escape-room-tournament-of-champions', poster: 'jBzkWU5z60AdqujOTL2ns26SLpj.jpg' },
    { title: 'Manchester by the Sea', year: 2016, director: 'Kenneth Lonergan', seen: '2019',
      img: IMG + 'fjk4eE8Ypke4YLv5A3ArDH4GzYH.jpg', url: TMDB + '334541-manchester-by-the-sea', poster: 'o9VXYOuaJxCEKOxbA86xqtwmqYn.jpg' },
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
    { title: 'The Silence of the Lambs', year: 1991, director: 'Jonathan Demme',
      img: IMG + 'mbOx1wxMLikzwWUO9TKAcFIy6op.jpg', url: TMDB + '274-the-silence-of-the-lambs', poster: 'uS9m8OBk1A8eM9I042bx8XXpqAq.jpg', note: '突然意识到《沉默的羔羊》中年少的Clarice抱着羊羔泪流出走的一幕也是某种程度上的都灵之马' },
    { title: 'Pirates of the Caribbean: The Curse of the Black Pearl', year: 2003, director: 'Gore Verbinski',
      img: IMG + 'uRNgkJSkNBFbbn9fPsEjDIy8Sh3.jpg', url: TMDB + '22-pirates-of-the-caribbean-the-curse-of-the-black-pearl', poster: 'poHwCZeWzJCShH7tOjg8RIoyjcw.jpg' },
    { title: "Pirates of the Caribbean: Dead Man's Chest", year: 2006, director: 'Gore Verbinski', venue: 'mojar',
      img: IMG + 'vr6n6ZFUZvedvIlhfYcbCWcaKyW.jpg', url: TMDB + '58-pirates-of-the-caribbean-dead-man-s-chest', poster: 'uXEqmloGyP7UXAiphJUu2v2pcuE.jpg', note: '根本听不见台词和配乐，我俩也没说话，就就着字幕硬生生看完了两部。' },
    { title: "Pirates of the Caribbean: At World's End", year: 2007, director: 'Gore Verbinski', venue: 'mojar',
      img: IMG + '1jHxkVXMI5s3vRiyiZooUy1shB5.jpg', url: TMDB + '285-pirates-of-the-caribbean-at-world-s-end', poster: 'jGWpG4YhpQwVmjyHEGkxEkeRf0S.jpg' },
    { title: 'Pirates of the Caribbean: On Stranger Tides', year: 2011, director: 'Rob Marshall',
      img: IMG + 'uzIGtyS6bbnJzGsPL93WCF1FWm8.jpg', url: TMDB + '1865-pirates-of-the-caribbean-on-stranger-tides', poster: 'keGfSvCmYj7CvdRx36OdVrAEibE.jpg' },
    { title: 'Pirates of the Caribbean: Dead Men Tell No Tales', year: 2017, director: 'Joachim Rønning & Espen Sandberg',
      img: IMG + '7C921eWK06n12c1miRXnYoEu5Yv.jpg', url: TMDB + '166426-pirates-of-the-caribbean-dead-men-tell-no-tales', poster: '6lAPOAFYFWIO3SQRemEY2wInQMC.jpg' },
    // 2018 — from an old list; only the year survives. Newest of the year first.
    { title: '影', year: 2018, director: 'Zhang Yimou', seen: '2018',
      img: IMG + '1A0h3Bek2eyxHNRikyZdXDGXxdS.jpg', url: TMDB + '463319', poster: 'h0iIEYdJ65xXiKjwtdUXy0bG07x.jpg' },
    { title: 'Hotel Transylvania 3: Summer Vacation', year: 2018, director: 'Genndy Tartakovsky', seen: '2018',
      img: IMG + 'gvUYIHWzq7r3KuzAaKvly2h0SjM.jpg', url: TMDB + '400155-hotel-transylvania-3-summer-vacation', poster: 'lzE5BwGQea1nek7TPXUuC5AZ6rq.jpg' },
    { title: '江湖儿女', year: 2018, director: 'Jia Zhangke', seen: '2018',
      img: IMG + 'eLqkx8A6NoYfVf9EKHEOJf5ljxk.jpg', url: TMDB + '441393', poster: 'l6UkF23uWkO25x7UEMnT0H4R5GR.jpg' },
    { title: '万引き家族', year: 2018, director: 'Hirokazu Kore-eda', seen: '2018',
      img: IMG + 'dVRkhmtDn3EiyhX6c9SfL7klCoU.jpg', url: TMDB + '505192', poster: '4nfRUOv3LX5zLn98WS1WqVBk9E9.jpg' },
    { title: '一出好戏', year: 2018, director: 'Huang Bo', seen: '2018',
      img: IMG + 'bVbOOjbtvlMShUNfrVQxPmZiII2.jpg', url: TMDB + '535170', poster: 'gHCKsCcjGwERPGvZa4JUrfKbi2F.jpg' },
    { title: '快把我哥带走', year: 2018, director: 'Cheng Fenfen', seen: '2018',
      img: IMG + '6rEquC3i0iH2eY9otMLXc6GP831.jpg', url: TMDB + '543628', poster: '13LfNxb54HHSxgvnnLVRm4NKX49.jpg' },
    { title: 'Mission: Impossible - Fallout', year: 2018, director: 'Christopher McQuarrie', seen: '2018',
      img: IMG + '5jnoAA74Qwb5w6B9FMvnc20n6Ie.jpg', url: TMDB + '353081-mission-impossible-fallout', poster: 'AkJQpZp9WoNdj7pLYSj1L0RcMMN.jpg' },
    { title: 'Skyscraper', year: 2018, director: 'Rawson Marshall Thurber', seen: '2018',
      img: IMG + 'oMKFQmoVgB69fyXfSMu0lGlHJP2.jpg', url: TMDB + '447200-skyscraper', poster: '52ml62vClzrlqvXZq2FEW6UF6c1.jpg' },
    { title: '西虹市首富', year: 2018, director: 'Yan Fei & Peng Damo', seen: '2018',
      img: IMG + 'huJOhVMWb3slceLm6ftmOir2RHl.jpg', url: TMDB + '538331', poster: 'AlvbSlFnAAnE7k3r2INbG5Ydb3K.jpg' },
    { title: '邪不压正', year: 2018, director: 'Jiang Wen', seen: '2018',
      img: IMG + 'jNR8Y9e0x8TLHvsBs1RXzVwcnYy.jpg', url: TMDB + '503235', poster: 'cTq6MDrP4ighdavPDw3xyp8UWw7.jpg' },
    { title: '我不是药神', year: 2018, director: 'Wen Muye', seen: '2018',
      img: IMG + 'dDQho10aLlZNJ2Gq6fcCx2t8aQQ.jpg', url: TMDB + '532753', poster: 'xxtK8DWdIwdxF5X2TJcIRDSEtE6.jpg' },
    { title: '动物世界', year: 2018, director: 'Han Yan', seen: '2018',
      img: IMG + 'tQahfiUjOFPSDCfJ0vc4apVIQGp.jpg', url: TMDB + '518764', poster: 'kxc25B05Gq4CbCoWbyTFf9iF0wn.jpg' },
    { title: 'Escape Plan 2: Hades', year: 2018, director: 'Steven C. Miller', seen: '2018',
      img: IMG + 'xIAaN3AQqaJiN5RJ0WsmBady8Hq.jpg', url: TMDB + '440471-escape-plan-2-hades', poster: 'A6tb8JNrie2qT8JC2tGqshayuck.jpg' },
    { title: 'Jurassic World: Fallen Kingdom', year: 2018, director: 'J. A. Bayona', seen: '2018',
      img: IMG + 'gBmrsugfWpiXRh13Vo3j0WW55qD.jpg', url: TMDB + '351286-jurassic-world-fallen-kingdom', poster: 'x2Us3jR6ToMJjbcPbLimYoxf6xr.jpg' },
    { title: 'Incredibles 2', year: 2018, director: 'Brad Bird', seen: '2018',
      img: IMG + 'mabuNsGJgRuCTuGqjFkWe1xdu19.jpg', url: TMDB + '260513-incredibles-2', poster: '9lFKBtaVIhP7E2Pk0IY1CwTKTMZ.jpg' },
    { title: 'Ocean\'s Eight', year: 2018, director: 'Gary Ross', seen: '2018',
      img: IMG + 'scQf03Fm3jeyv4FH04qvi4fp4wh.jpg', url: TMDB + '402900-ocean-s-eight', poster: 'MvYpKlpFukTivnlBhizGbkAe3v.jpg' },
    { title: 'Solo: A Star Wars Story', year: 2018, director: 'Ron Howard', seen: '2018',
      img: IMG + '7LZ0K4FsALrt7OeNIGOVLNuKQRU.jpg', url: TMDB + '348350-solo-a-star-wars-story', poster: '4oD6VEccFkorEBTEDXtpLAaz0Rl.jpg' },
    { title: 'A Quiet Place', year: 2018, director: 'John Krasinski', seen: '2018',
      img: IMG + 'nHRUtBwFNnNN70vcQ7lAsjc2T6S.jpg', url: TMDB + '447332-a-quiet-place', poster: 'nAU74GmpUk7t5iklEp3bufwDq4n.jpg' },
    { title: '我是你妈', year: 2018, director: 'Zhang Xiao', seen: '2018',
      img: IMG + '1gozxDOrDdXgbfrXo01LslJQLV8.jpg', url: TMDB + '522917', poster: 'z27SIzj5utEv3ak0cBMHTkmBy5d.jpg' },
    { title: 'Avengers: Infinity War', year: 2018, director: 'Anthony Russo & Joe Russo', seen: '2018',
      img: IMG + 'mDfJG3LC3Dqb67AZ52x3Z0jU0uB.jpg', url: TMDB + '299536-avengers-infinity-war', poster: '7WsyChQLEftFiDOVTGkv3hFpyyt.jpg' },
    { title: 'DESTINY 鎌倉ものがたり', year: 2017, director: 'Takashi Yamazaki', seen: '2018',
      img: IMG + 'yuKD3TjbRIKFmMaJceXMZaFcmUr.jpg', url: TMDB + '492136-destiny', poster: 'h7FFTr5zUvOuiZmyYOMSMcedJ87.jpg' },
    { title: '后来的我们', year: 2018, director: 'René Liu', seen: '2018',
      img: IMG + '891MRTCJkqnxgkvatKg6ImBRJ8u.jpg', url: TMDB + '508747', poster: '45tKwttzp8Ac47DbjtA6NV12F1r.jpg' },
    { title: '幕后玩家', year: 2018, director: 'Ren Peng-Yuan', seen: '2018',
      img: IMG + 'oZ5RP0WYMqWYA8WxoADoHd2aQfU.jpg', url: TMDB + '521871', poster: 'aKpQdfHPY5eKJENBuTboizXR1s3.jpg' },
    { title: 'Isle of Dogs', year: 2018, director: 'Wes Anderson', seen: '2018',
      img: IMG + 'jB5zHG1eHh0OC1S61itXNApZlLD.jpg', url: TMDB + '399174-isle-of-dogs', poster: '4C7ZHv5LUPq7XzxC3nq8mBr77sP.jpg' },
    { title: 'Снежная королева 3. Огонь и лед', year: 2016, director: 'Aleksey Tsitsilin', seen: '2018',
      img: IMG + 'zfpmUM0h0KuhAJ0yz8LF7o21O06.jpg', url: TMDB + '362058-3', poster: 'nZmUrl59UXIC1pXrviJMB3ERCnv.jpg' },
    { title: 'Annihilation', year: 2018, director: 'Alex Garland', seen: '2018',
      img: IMG + '9trZvBr44UGedUOiGo3jgSUw13e.jpg', url: TMDB + '300668-annihilation', poster: '4YRplSk6BhH6PRuE9gfyw9byUJ6.jpg' },
    { title: 'Ready Player One', year: 2018, director: 'Steven Spielberg', seen: '2018',
      img: IMG + '5a7lMDn3nAj2ByO0X1fg6BhUphR.jpg', url: TMDB + '333339-ready-player-one', poster: 'pU1ULUq8D3iRxl1fdX2lZIzdHuI.jpg' },
    { title: 'Pacific Rim: Uprising', year: 2018, director: 'Steven S. DeKnight', seen: '2018',
      img: IMG + 'oMaj75G2WFw66xI1TREg1hrToSg.jpg', url: TMDB + '268896-pacific-rim-uprising', poster: 'nFWhttU8PM50t25NPdy7PE7rv3G.jpg' },
    { title: 'Le Grand Méchant Renard et autres contes...', year: 2017, director: 'Benjamin Renner & Patrick Imbert', seen: '2018',
      img: IMG + 'xte6dUGLvFss0ZJIau9avtrfTQR.jpg', url: TMDB + '453191-le-grand-mechant-renard-et-autres-contes', poster: '3Nib5a3p2O7yPFSTTNwChp0cnsh.jpg' },
    { title: 'The Shape of Water', year: 2017, director: 'Guillermo del Toro', seen: '2018',
      img: IMG + 'abirSHwWgKajV3hXhaIR5lcCIXe.jpg', url: TMDB + '399055-the-shape-of-water', poster: '9zfwPffUXpBrEP26yp0q1ckXDcj.jpg' },
    { title: 'Intouchables', year: 2011, director: 'Éric Toledano & Olivier Nakache', seen: '2018',
      img: IMG + 'q6OGlZ1KMEb14AC8KbPCxyNOal6.jpg', url: TMDB + '77338-intouchables', poster: '1QU7HKgsQbGpzsJbJK4pAVQV9F5.jpg' },
    { title: 'Black Panther', year: 2018, director: 'Ryan Coogler', seen: '2018',
      img: IMG + '19Ed4XgjahPm4U8JT7SnntERIlt.jpg', url: TMDB + '284054-black-panther', poster: 'uxzzxijgPIY7slzFvMotPv8wjKA.jpg' },
    { title: 'Three Billboards Outside Ebbing, Missouri', year: 2017, director: 'Martin McDonagh', seen: '2018',
      img: IMG + 'oQHF0Y4gCw6VdPmapjsbZoxY2ht.jpg', url: TMDB + '359940-three-billboards-outside-ebbing-missouri', poster: 'bRYLt8fV82tdVoDppSFTZIcJiLN.jpg' },
    { title: '闺蜜2', year: 2018, director: 'Barbara Wong Chun-chun', seen: '2018',
      img: IMG + 'iHGLA5iVEUoSp49FVoecUL6HrF6.jpg', url: TMDB + '457591-2', poster: 'aAzrPeJRW9MFmkiNx9UtfIJNN6w.jpg' },
    { title: 'Black Water', year: 2018, director: 'Pasha Patriki', seen: '2018',
      img: IMG + 'noNMHp461qETqftTGRC4xJtJ8Pf.jpg', url: TMDB + '454615-black-water', poster: 'qvcJ2gPPELyoGkuUgVZ3JV7Jxb8.jpg' },
    { title: '祖宗十九代', year: 2018, director: 'Guo Degang', seen: '2018',
      img: IMG + 'uC60nAD1LDFCWT1bYf5XGkvD8iF.jpg', url: TMDB + '514617', poster: 'nb9M9R2ehAff5a5IKmlnzM9xAMN.jpg' },
    { title: '红海行动', year: 2018, director: 'Dante Lam Chiu-yin', seen: '2018',
      img: IMG + 'zYWgVYAI7elv6lpnXCyUtIkSOpM.jpg', url: TMDB + '460555', poster: '6ctXBO0o5fKQvGdSJsPc8TAYCvp.jpg' },
    { title: '唐人街探案2', year: 2018, director: 'Chen Sicheng', seen: '2018',
      img: IMG + '2PtF8iqJyac3waFfwNPaCnLrOUn.jpg', url: TMDB + '505513-2', poster: 'p88dG7zfvne14Fn2UHFa2lqijyE.jpg' },
    { title: '西游记女儿国', year: 2018, director: 'Soi Cheang', seen: '2018',
      img: IMG + 'w5wRVjmHrHrBuhwtYMcbqGrYT2w.jpg', url: TMDB + '437543', poster: 'zMYnxPIkUVaRIuTpS77B8hLGkBB.jpg' },
    { title: '捉妖记2', year: 2018, director: 'Raman Hui Shing-Ngai', seen: '2018',
      img: IMG + 'gKDuRB6Uj3gzF8Dd85DOtkxi7KC.jpg', url: TMDB + '497984-2', poster: '9wOkj2VXLvqUPQ77MUzgzuz6Cv5.jpg' },
    { title: 'Peter Rabbit', year: 2018, director: 'Will Gluck', seen: '2018',
      img: IMG + '1wj8H9gdtkb98Tl3zu0hrHfW0qw.jpg', url: TMDB + '381719-peter-rabbit', poster: 'lugOvdaNpbVGQK9TyMRDiUbLtY6.jpg' },
    { title: 'Fifty Shades Freed', year: 2018, director: 'James Foley', seen: '2018',
      img: IMG + '9ywA15OAiwjSTvg3cBs9B7kOCBF.jpg', url: TMDB + '337167-fifty-shades-freed', poster: 'jjPJ4s3DWZZvI4vw8Xfi4Vqa1Q8.jpg' },
    { title: '南极之恋', year: 2018, director: 'Wu Youyin', seen: '2018',
      img: IMG + 'xCDY0NOxavNUc6JCfAKmXqMc0LB.jpg', url: TMDB + '502086', poster: 'u9YKjzJX4B8LcIEZbe2Lyvxu6rl.jpg' },
    { title: 'Duck Duck Goose', year: 2018, director: 'Christopher Jenkins', seen: '2018',
      img: IMG + 'cn6SzcqqJslI787kthET65T19fU.jpg', url: TMDB + '375107-duck-duck-goose', poster: '7XURM64DYa9DpS70I2rM4suvq1s.jpg' },
    { title: 'Maze Runner: The Death Cure', year: 2018, director: 'Wes Ball', seen: '2018',
      img: IMG + 'zGCfnZ3bCowMY9So9ZGpsyuOYl3.jpg', url: TMDB + '336843-maze-runner-the-death-cure', poster: 's8K0US4tUEoOrQ1LDh0eppuwGDx.jpg' },
    { title: 'Wonder', year: 2017, director: 'Stephen Chbosky', seen: '2018',
      img: IMG + 'b7xQ5fuyVO4c24igizCfPgF6n7q.jpg', url: TMDB + '406997-wonder', poster: 'sONh3LYGFcVDTy8pm1tbSOB13Li.jpg' },
    { title: 'सीक्रेट सुपरस्टार', year: 2017, director: 'Advait Chandan', seen: '2018',
      img: IMG + 'yrQTyiJpki9dCuIU0bGhGXBu7Zh.jpg', url: TMDB + '441889', poster: 'muBWxzSCZzElvLrHvN0ZbdS3FQw.jpg' },
    { title: 'Jackie', year: 2016, director: 'Pablo Larraín', seen: '2018',
      img: IMG + 'lF41LYBSLVpZ61rZci471pqi6UW.jpg', url: TMDB + '376866-jackie', poster: 'nF9N33PfhizMEzbfxHoxXBo2vx9.jpg' },
    { title: '英雄本色2018', year: 2018, director: 'Ding Sheng', seen: '2018',
      img: IMG + '3K7LUBE6vADQQLexdCy3VrlWjty.jpg', url: TMDB + '497768', poster: 't8qGa6DfvqRMbTTEwgFzGEDEk6r.jpg' },
    { title: '我是好人', year: 2018, director: 'Xing Jianjun', seen: '2018',
      img: IMG + 'rUpCSKxIFs9ca9kWmI1Cc6GdbNw.jpg', url: TMDB + '806462', poster: 'ijHew9EdtUD1S7ziVpAHGh8Zi3P.jpg' },
    { title: 'Suburbicon', year: 2017, director: 'George Clooney', seen: '2018',
      img: IMG + 'dmgFJdivUmV4vGLkbPD49KVjlHx.jpg', url: TMDB + '395458-suburbicon', poster: 'yqYwf0kPK2SaCWM80msl4nYK6U7.jpg' },
    { title: 'Салют-7', year: 2017, director: 'Klim Shipenko', seen: '2018',
      img: IMG + 'ixSWXuavLZsAedVDM2ntEV8LJ2J.jpg', url: TMDB + '438740-7', poster: 's2ktgF2ze4aVt9bXBUvxFJllqyd.jpg' },
    { title: '卧底巨星', year: 2018, director: 'Vincent Kok Tak-chiu', seen: '2018',
      img: IMG + '8CJypIEFZ9ldtg6y6JXzeeoL8D9.jpg', url: TMDB + '498419', poster: 'eFVaLgwXb9rZRhR7ecXXLmqSq2G.jpg' },
    { title: '无问西东', year: 2018, director: 'Fangfang Li', seen: '2018',
      img: IMG + 'arULWjWheaUhyOyn6aNhsFZoMiz.jpg', url: TMDB + '289930', poster: 'szMFnofjf6RZN596GVlDVmf1CSP.jpg' },
    { title: '7 Guardians of the Tomb', year: 2018, director: 'Kimble Rendall', seen: '2018',
      img: IMG + '2CjY7TiNDKhuI0rk8K0Vq0UvIHZ.jpg', url: TMDB + '409582-7-guardians-of-the-tomb', poster: 'lBW7Aq7RzsFbrnmn9RCkpd6GbXf.jpg' },
  ];

  const el = (tag, cls, text) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  };
  const MONTHS = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC'];
  const parts = (iso) => /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || '');
  const monthOnly = (iso) => /^(\d{4})-(\d{2})$/.exec(iso || '');
  const yearOnly = (iso) => /^\d{4}$/.test(iso || '');
  const stamp = (iso) => {
    const m = parts(iso);
    if (m) return `${+m[3]} ${MONTHS[+m[2] - 1]} ${m[1]}`;
    const my = monthOnly(iso);
    if (my) return `${MONTHS[+my[2] - 1]} ${my[1]}`;
    return yearOnly(iso) ? iso : '';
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
      const y = yearOnly(key);
      label.append(el('h2', 'sheet-mon', m ? MONTHS[+m[2] - 1] : y ? key : 'N/D'));
      label.append(el('p', 'sheet-count', `${m ? m[1] : y ? 'sometime' : 'undated'} · ${list.length} ${list.length === 1 ? 'film' : 'films'}`));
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
      when.append(el('span', 'stub-my', d ? `${MONTHS[+d[2] - 1]} ${d[1]}` : stamp(f.seen) || 'date lost'));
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
