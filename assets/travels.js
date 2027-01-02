/* ANNEMI — Travels
   Everything on travels.html (the map, the routes, the journal pages with their
   postmarks and photographs) and the fridge of magnets in the Gallery is
   rendered from the two lists below. Pictures: postmarks.js and magnets.js.

   1. PLACES — every city once. `at` is [latitude, longitude], as copied from any map app.
        key: { name: 'Chongqing', zh: '重庆', at: [29.56, 106.55] }
        zh is only for places in China; everywhere else is written in English alone.
        (add label: 'left' to print the name on the left of the dot, when two places sit close together)

   2. TRIPS — one entry per trip. Only `place` and `from` are required:
        place    key of the place the postmark is from
        route    keys in the order travelled, e.g. ['xian', 'chongqing', 'xian'] — drawn on the map
        by       'air' (dashed great-circle line) · 'rail' · 'road' · 'sea' (solid line); default 'air'.
                 One word for the whole trip, or a list with one per leg: ['air', 'road', 'air'].
                 '' when I don't say how (a plain line, and no 'By …')
        from     'YYYY-MM-DD' (or 'YYYY-MM', or 'YYYY') — the day I left
        to       same format — the day I came back (optional)
        note     a line of my own
        quiet    true: the captions show in the viewer only, not under the photographs
        log      what I wrote on the way, in order (optional); each: { on: '17 May', at: 'Bloomington', say: '…' }
                 (\n in say starts a new line); pics: ['07', …] shows shots + '07-sm.jpg', and '07.jpg' in the viewer;
                 'gull.mp4' shows shots + 'gull-sm.jpg' and plays shots + 'gull.mp4'
        photos   my own photographs, shown as stamps; each one:
                   src   the small file (about 600px wide), e.g. 'gallery/travels/2026-chongqing-01-sm.jpg'
                   lg    the large file for the viewer (optional; falls back to src); an .mp4 here plays as a video
                   cap   caption (optional)
                   tall  true for a portrait photograph
                   at    where it was taken, when that is not the trip's main place (optional)
                   by    who took it, when it wasn't me (optional)
*/
(function () {
  'use strict';

  // Coastlines: Natural Earth 1:50m land (public domain), via the world-atlas package.
  // Land only, on purpose: the map draws no borders.
  const LAND_URL = 'https://cdn.jsdelivr.net/npm/world-atlas@2/land-50m.json';
  // The meridian in the middle of the map. 150°E puts the Pacific in the centre,
  // so Asia sits on the left, the Americas on the right, and the seam runs down the Atlantic.
  const CENTER = 150;

  const PLACES = {
    xian:      { name: "Xi'an",     zh: '西安', at: [34.26, 108.94] },
    chongqing: { name: 'Chongqing', zh: '重庆', at: [29.56, 106.55] },
    chengdu:   { name: 'Chengdu',   zh: '成都', at: [30.66, 104.07] },
    shenyang:  { name: 'Shenyang',  zh: '沈阳', at: [41.80, 123.43] },
    shanghai:  { name: 'Shanghai',  zh: '上海', at: [31.23, 121.47] },
    nanjing:   { name: 'Nanjing',   zh: '南京', at: [32.06, 118.80], label: 'left' },
    zhenjiang: { name: 'Zhenjiang', zh: '镇江', at: [32.19, 119.42] },
    suzhou:    { name: 'Suzhou',    zh: '苏州', at: [31.30, 120.58], label: 'left' },
    xiamen:    { name: 'Xiamen',    zh: '厦门', at: [24.48, 118.09] },
    qinhuangdao: { name: 'Qinhuangdao', zh: '秦皇岛', at: [39.94, 119.60] },
    guangzhou: { name: 'Guangzhou', zh: '广州', at: [23.13, 113.26] },
    nanning:   { name: 'Nanning',   zh: '南宁', at: [22.82, 108.37], label: 'left' },
    beihai:    { name: 'Beihai',    zh: '北海', at: [21.48, 109.12] },
    otaru:     { name: 'Otaru',     at: [43.19, 140.99] },
    hakodate:  { name: 'Hakodate',  at: [41.77, 140.73] },
    tokyo:     { name: 'Tokyo',     at: [35.71, 139.80] },
    kyoto:     { name: 'Kyoto',     at: [35.01, 135.77], label: 'left' },
    azusa:     { name: 'Azusa',     at: [34.13, -117.91] },
    newyork:   { name: 'New York',  at: [40.71, -74.01], label: 'left' },
    oxford:    { name: 'Oxford, Ohio', at: [39.51, -84.74], label: 'left' },
    cvg:       { name: 'Cincinnati', at: [39.05, -84.66] },
    kona:      { name: 'Kona',      at: [19.64, -155.99], label: 'left' },
    losangeles:  { name: 'Los Angeles', at: [34.05, -118.24], label: 'left' },
    longbeach:   { name: 'Long Beach', at: [33.77, -118.19], label: 'left' },
    bombaybeach: { name: 'Bombay Beach', at: [33.35, -115.73] },
    sanjose:   { name: 'San Jose',  at: [37.34, -121.89], label: 'left' },
    seattle:   { name: 'Seattle',   at: [47.61, -122.33] },
    orlando:   { name: 'Orlando',   at: [28.54, -81.38] },
    pittsburgh: { name: 'Pittsburgh', at: [40.44, -79.99] },
    newhaven:  { name: 'New Haven', at: [41.31, -72.93] },
    ithaca:    { name: 'Ithaca',    at: [42.44, -76.50], label: 'left' },
    chicago:   { name: 'Chicago',   at: [41.88, -87.63], label: 'left' },
    boston:    { name: 'Boston',    at: [42.36, -71.06] },
    winstonsalem:  { name: 'Winston-Salem', at: [36.13, -80.28] },
    southcarolina: { name: 'South Carolina', at: [34.85, -82.39] },
    atlanta:   { name: 'Atlanta',   at: [33.75, -84.39] },
    alabama:   { name: 'Alabama',   at: [33.52, -86.80], label: 'left' },
    tennessee: { name: 'Tennessee', at: [36.16, -86.78], label: 'left' },
    kentucky:  { name: 'Kentucky',  at: [38.25, -85.76], label: 'left' },
    bloomington: { name: 'Bloomington', at: [39.17, -86.53], label: 'left' },
    indianapolis: { name: 'Indianapolis', at: [39.77, -86.16] },
    madison:   { name: 'Madison',   at: [43.07, -89.40], label: 'left' },
    stpaul:    { name: 'St. Paul',  at: [44.95, -93.09] },
    rosebud:   { name: 'Rosebud',   at: [46.28, -106.44] },
    billings:  { name: 'Billings',  at: [45.78, -108.50], label: 'left' },
    yellowstone: { name: 'Yellowstone', at: [44.46, -110.83], label: 'left' },
    denver:    { name: 'Denver',    at: [39.74, -104.99], label: 'left' },
    stlouis:   { name: 'St. Louis', at: [38.63, -90.20], label: 'left' },
    washington: { name: 'Washington, D.C.', at: [38.91, -77.04] },
    santabarbara: { name: 'Santa Barbara', at: [34.42, -119.70], label: 'left' },
    keaau:     { name: 'Keaʻau',    at: [19.62, -155.04] },
    hilo:      { name: 'Hilo',      at: [19.72, -155.08] },
    honolulu:  { name: 'Honolulu',  at: [21.31, -157.86], label: 'left' },
    minneapolis: { name: 'Minneapolis', at: [44.98, -93.27] },
    osaka:     { name: 'Osaka',     at: [34.69, 135.50], label: 'left' },
    nara:      { name: 'Nara',      at: [34.69, 135.80] },
    hangzhou:  { name: 'Hangzhou',  zh: '杭州', at: [30.27, 120.16] },
    qinghai:   { name: 'Qinghai',   zh: '青海', at: [36.75, 100.40], label: 'left' },
    xining:    { name: 'Xining',    zh: '西宁', at: [36.62, 101.78] },
    yinchuan:  { name: 'Yinchuan',  zh: '银川', at: [38.49, 106.23] },
    lanzhou:   { name: 'Lanzhou',   zh: '兰州', at: [36.06, 103.83] },
    dali:      { name: 'Dali',      zh: '大理', at: [25.69, 100.16], label: 'left' },
    lijiang:   { name: 'Lijiang',   zh: '丽江', at: [26.87, 100.23], label: 'left' },
    kunming:   { name: 'Kunming',   zh: '昆明', at: [25.04, 102.71] },
    genhe:     { name: 'Genhe',     zh: '根河', at: [50.78, 121.52] },
    mohe:      { name: 'Mohe',      zh: '漠河', at: [52.97, 122.54] },
    kameoka:   { name: 'Kameoka',   at: [35.01, 135.58], label: 'left' },
    arashiyama: { name: 'Arashiyama', at: [35.02, 135.67], label: 'left' },
    beijing:   { name: 'Beijing',   zh: '北京', at: [39.90, 116.41], label: 'left' },
    weizhou:   { name: 'Weizhou Island', zh: '涠洲岛', at: [21.04, 109.12] },
    xiahe:     { name: 'Xiahe',     zh: '夏河', at: [35.19, 102.51], label: 'left' },
    huaibei:   { name: 'Huaibei',   zh: '淮北', at: [33.96, 116.80] },
    paris:     { name: 'Paris',     at: [48.86, 2.35] },
    moscow:    { name: 'Moscow',    at: [55.75, 37.62] },
    halfmoonbay: { name: 'Half Moon Bay', at: [37.46, -122.43], label: 'left' },
    monterey:  { name: 'Monterey',  at: [36.60, -121.89], label: 'left' },
    northdakota: { name: 'North Dakota', at: [46.81, -100.78] },
    kansas:    { name: 'Kansas',    at: [38.88, -99.33], label: 'left' },
    changsha:  { name: 'Changsha',  zh: '长沙', at: [28.23, 112.94] },
  };

  // Been there, but the dates are not written down anywhere: a pin on the map and a magnet, no page.
  // Once a date turns up, make a trip of it in TRIPS and take the name out of here.
  const ELSEWHERE = ['arashiyama', 'osaka', 'paris', 'moscow', 'xiahe', 'huaibei', 'hangzhou', 'qinghai', 'xining', 'yinchuan', 'lanzhou', 'dali', 'kunming', 'genhe', 'mohe', 'changsha'];

  const TRIPS = [
    // 2019–2022: the dates are the nights I stayed there.
    { place: 'nanjing',
      route: ['nanjing', 'zhenjiang', 'suzhou', 'xiamen'], by: '', from: '2019-01-06', to: '2019-01-18',
      shots: 'gallery/travels/2019-',
      log: [
        { at: 'Nanjing', pics: ['nanjing-01', 'nanjing-02', 'nanjing-03', 'nanjing-04', 'nanjing-05', 'nanjing-06', 'nanjing-07'] },
        { at: 'Zhenjiang', pics: ['zhenjiang-01', 'zhenjiang-02', 'zhenjiang-03', 'zhenjiang-04', 'zhenjiang-05', 'zhenjiang-06', 'zhenjiang-07'] },
        { at: 'Suzhou', pics: ['suzhou-01', 'suzhou-02', 'suzhou-03', 'suzhou-04', 'suzhou-05', 'suzhou-06', 'suzhou-07', 'suzhou-08', 'suzhou-09'] },
        { at: 'Xiamen', pics: ['xiamen-01', 'xiamen-02', 'xiamen-03', 'xiamen-04', 'xiamen-05', 'xiamen-06', 'xiamen-07', 'xiamen-08', 'xiamen-09'] },
      ] },
    { place: 'tokyo',
      route: ['otaru', 'hakodate', 'tokyo', 'kyoto', 'kameoka', 'nara'], by: ['', 'rail', '', 'rail', ''], from: '2019-05-02', to: '2019-05-14',
      shots: 'gallery/travels/2019-',
      log: [
        { at: 'Otaru', pics: ['otaru-01', 'otaru-02', 'otaru-03', 'otaru-04', 'otaru-05', 'otaru-06'] },
        { at: 'Hakodate', pics: ['hakodate-01', 'hakodate-02', 'hakodate-03', 'hakodate-04', 'hakodate-05', 'hakodate-06', 'hakodate-07', 'hakodate-08', 'hakodate-09'] },
        { at: 'Tokyo', pics: ['tokyo-01', 'tokyo-02', 'tokyo-03', 'tokyo-04', 'tokyo-05', 'tokyo-06', 'tokyo-07', 'tokyo-08'] },
        { at: 'Kyoto', pics: ['kyoto-01', 'kyoto-02', 'kyoto-03', 'kyoto-04', 'kyoto-05', 'kyoto-06'] },
        { on: '12 May', at: 'Kameoka', pics: ['kameoka-01', 'kameoka-02', 'kameoka-03', 'kameoka-04', 'kameoka-05', 'kameoka-06', 'kameoka-07'] },
        { at: 'Nara', pics: ['nara-01', 'nara-02', 'nara-03', 'nara-04', 'nara-05', 'nara-06'] },
      ] },
    { place: 'chongqing', from: '2019-07-04', to: '2019-07-06',
      shots: 'gallery/travels/2019-',
      log: [
        { at: 'Chongqing', pics: ['chongqing-01', 'chongqing-02', 'chongqing-03', 'chongqing-04', 'chongqing-05', 'chongqing-06', 'chongqing-07', 'chongqing-08', 'chongqing-09'] },
      ] },
    // Summer 2019; the month is forgotten
    { place: 'lijiang', from: '2019', season: 'Summer', sort: '2019-07-15',
      shots: 'gallery/travels/2019-',
      log: [
        { at: 'Lijiang', pics: ['lijiang-01', 'lijiang-02', 'lijiang-03', 'lijiang-04', 'lijiang-05', 'lijiang-06', 'lijiang-07'] },
      ] },
    { place: 'qinhuangdao', from: '2019-07-23', to: '2019-07-25' },
    { place: 'shanghai', from: '2019-08-03', to: '2019-08-07' },
    { place: 'azusa', from: '2019-11-22', to: '2019-11-26',
      shots: 'gallery/travels/2019-',
      log: [
        { at: 'Los Angeles', pics: ['losangeles-01', 'losangeles-02', 'losangeles-03', 'losangeles-04', 'losangeles-05', 'losangeles-06', 'losangeles-07', 'losangeles-08', 'losangeles-09'] },
      ] },
    { place: 'chengdu', from: '2020-07-10', to: '2020-07-13' },
    { place: 'shanghai', from: '2020-09-03', to: '2020-09-10' },
    { place: 'guangzhou', from: '2020-11-07', to: '2020-11-08' },
    { place: 'beihai',
      route: ['nanning', 'beihai'], by: '', from: '2020-11-27', to: '2020-12-02' },
    { place: 'chongqing',
      route: ['chengdu', 'chongqing'], by: '', from: '2020-12-23', to: '2020-12-26' },
    { place: 'chengdu', from: '2021-02-22', to: '2021-02-24' },
    { place: 'chengdu', from: '2021-03-10', to: '2021-03-17' },
    { place: 'chengdu', from: '2021-04-18', to: '2021-04-19' },
    { place: 'chengdu', from: '2021-05-13', to: '2021-05-16' },
    { place: 'chicago', from: '2022-09-04', to: '2022-09-06' },
    { place: 'tokyo', from: '2023-04-18', note: '这辈子和羽田机场过不去了',
      photos: [
        { src: 'gallery/marginalia/2023/2023-04-18_0729_2.jpg', lg: 'gallery/marginalia/2023/2023-04-18_0729_2.jpg', at: 'Haneda Airport, Tokyo' },
      ] },
    { place: 'losangeles',
      route: ['cvg', 'losangeles', 'longbeach', 'bombaybeach'], by: ['air', 'road', 'road'], from: '2023-05-13', to: '2023-05-16',
      photos: [
        { src: 'gallery/travels/2023-california-01-sm.jpg', lg: 'gallery/travels/2023-california-01.jpg', cap: '四年了我还是能把环影喝破产', at: 'Three Broomsticks, Los Angeles', tall: true },
        { src: 'gallery/travels/2023-california-02-sm.jpg', lg: 'gallery/travels/2023-california-02.jpg', cap: 'Night view · 14 May', at: 'Lookout Point Park, Los Angeles' },
        { src: 'gallery/travels/2023-california-03-sm.jpg', lg: 'gallery/travels/2023-california-03.jpg', cap: '冻死', at: 'California', tall: true },
        { src: 'gallery/travels/2023-california-04-sm.jpg', lg: 'gallery/travels/2023-california-04.jpg', cap: '15 May', at: "Mother's Beach, Long Beach", tall: true },
        { src: 'gallery/travels/2023-california-05-sm.jpg', lg: 'gallery/travels/2023-california-05.jpg', cap: '15 May', at: 'California' },
        { src: 'gallery/travels/2023-california-06-sm.jpg', lg: 'gallery/travels/2023-california-06.jpg', cap: '16 May', at: 'Ski Inn, Imperial County' },
        { src: 'gallery/travels/2023-california-07-sm.jpg', lg: 'gallery/travels/2023-california-07.jpg', cap: '16 May', at: 'California', tall: true, by: 'Mason Yu' },
      ] },
    { place: 'beijing', from: '2023-06-04',
      photos: [
        { src: 'gallery/marginalia/2023/2023-06-04_1152.jpg', lg: 'gallery/marginalia/2023/2023-06-04_1152.jpg', cap: '快乐了', at: '南门涮肉（北窪路店）', tall: true },
      ] },
    { place: 'chengdu', from: '2023-06-13', to: '2023-06-19',
      photos: [
        { src: 'gallery/marginalia/2023/2023-06-13_1830.jpg', lg: 'gallery/marginalia/2023/2023-06-13_1830.jpg', at: '鹤鸣，人民公园', tall: true },
        { src: 'gallery/marginalia/2023/2023-06-14_2219.jpg', lg: 'gallery/marginalia/2023/2023-06-14_2219.jpg', at: '耍酒馆（玉林店）' },
        { src: 'gallery/marginalia/2023/2023-06-19_2128.jpg', lg: 'gallery/marginalia/2023/2023-06-19_2128.jpg', cap: '炒面依旧好吃', at: '小明（玉林店）' },
      ] },
    { place: 'shenyang',
      route: ['xian', 'shenyang'], by: 'air', quiet: true, from: '2023-06',
      photos: [
        { src: 'gallery/travels/2023-shenyang-01-sm.jpg', lg: 'gallery/travels/2023-shenyang-01.jpg', cap: '屋檐与阴天', at: 'Shenyang Imperial Palace' },
        { src: 'gallery/travels/2023-shenyang-02-sm.jpg', lg: 'gallery/travels/2023-shenyang-02.jpg', cap: '瓷盘，两匹马', at: 'Shenyang Museum' },
        { src: 'gallery/travels/2023-shenyang-03-sm.jpg', lg: 'gallery/travels/2023-shenyang-03.jpg', cap: '青花瓶', at: 'Shenyang Museum', tall: true },
        { src: 'gallery/travels/2023-shenyang-04-sm.jpg', lg: 'gallery/travels/2023-shenyang-04.jpg', cap: '瓷盘，花枝和鸟', at: 'Shenyang Museum' },
        { src: 'gallery/travels/2023-shenyang-05-sm.jpg', lg: 'gallery/travels/2023-shenyang-05.jpg', cap: '菊花盆景', at: 'Shenyang Museum', tall: true },
        { src: 'gallery/travels/2023-shenyang-06-sm.jpg', lg: 'gallery/travels/2023-shenyang-06.jpg', cap: '提梁壶', at: 'Shenyang Museum', tall: true },
        { src: 'gallery/travels/2023-shenyang-07-sm.jpg', lg: 'gallery/travels/2023-shenyang-07.jpg', cap: '花卉盆景', at: 'Shenyang Museum', tall: true },
      ] },
    { place: 'seattle',
      route: ['cvg', 'seattle', 'cvg'], by: 'air', from: '2023-10',
      photos: [
        { src: 'gallery/travels/2023-seattle-01-sm.jpg', lg: 'gallery/travels/2023-seattle-01.jpg', at: 'Seattle' },
        { src: 'gallery/travels/2023-seattle-02-sm.jpg', lg: 'gallery/travels/2023-seattle-02.jpg', at: 'Seattle' },
        { src: 'gallery/travels/2023-seattle-03-sm.jpg', lg: 'gallery/travels/2023-seattle-03.jpg', at: 'Seattle', tall: true },
        { src: 'gallery/travels/2023-seattle-04-sm.jpg', lg: 'gallery/travels/2023-seattle-04.jpg', at: 'Seattle' },
        { src: 'gallery/travels/2023-seattle-05-sm.jpg', lg: 'gallery/travels/2023-seattle-05.jpg', at: 'Chihuly Garden and Glass', tall: true },
        { src: 'gallery/travels/2023-seattle-06-sm.jpg', lg: 'gallery/travels/2023-seattle-06.jpg', at: 'Chihuly Garden and Glass', tall: true },
        { src: 'gallery/travels/2023-seattle-07-sm.jpg', lg: 'gallery/travels/2023-seattle-07.jpg', at: 'Chihuly Garden and Glass', tall: true },
        { src: 'gallery/travels/2023-seattle-08-sm.jpg', lg: 'gallery/travels/2023-seattle-08.jpg', at: 'Chihuly Garden and Glass', tall: true },
        { src: 'gallery/travels/2023-seattle-09-sm.jpg', lg: 'gallery/travels/2023-seattle-09.jpg', at: 'Seattle', tall: true },
        { src: 'gallery/travels/2023-seattle-10-sm.jpg', lg: 'gallery/travels/2023-seattle-10.jpg', at: 'Chihuly Garden and Glass' },
        { src: 'gallery/travels/2023-seattle-11-sm.jpg', lg: 'gallery/travels/2023-seattle-11.jpg', at: 'Chihuly Garden and Glass', tall: true },
        { src: 'gallery/travels/2023-seattle-12-sm.jpg', lg: 'gallery/travels/2023-seattle-12.jpg', at: 'Chihuly Garden and Glass', tall: true },
        { src: 'gallery/travels/2023-seattle-13-sm.jpg', lg: 'gallery/travels/2023-seattle-13.jpg', at: 'Chihuly Garden and Glass', tall: true },
        { src: 'gallery/travels/2023-seattle-14-sm.jpg', lg: 'gallery/travels/2023-seattle-14.jpg', at: 'Chihuly Garden and Glass', tall: true },
        { src: 'gallery/travels/2023-seattle-15-sm.jpg', lg: 'gallery/travels/2023-seattle-15.jpg', at: 'Chihuly Garden and Glass', tall: true },
        { src: 'gallery/travels/2023-seattle-16-sm.jpg', lg: 'gallery/travels/2023-seattle-16.jpg', at: 'Chihuly Garden and Glass', tall: true },
      ] },
    { place: 'chengdu', from: '2023-12-26',
      photos: [
        { src: 'gallery/marginalia/2023/2023-12-26_0034.jpg', lg: 'gallery/marginalia/2023/2023-12-26_0034.jpg', at: '家酒吧（临江西路）' },
      ] },
    { place: 'weizhou',
      route: ['beihai', 'weizhou', 'beihai'], by: '', from: '2024-01-02', to: '2024-01-06', note: '故地重游，發現我其實並沒有自以為的那樣釋然。',
      photos: [
        { src: 'gallery/marginalia/2024/2024-01-05_0804.jpg', lg: 'gallery/marginalia/2024/2024-01-05_0804.jpg', at: 'Weizhou Island', tall: true },
        { src: 'gallery/marginalia/2024/2024-01-06_1746.jpg', lg: 'gallery/marginalia/2024/2024-01-06_1746.jpg', cap: '追日落成功', at: 'Beihai', tall: true },
        { src: 'gallery/marginalia/2024/2024-01-06_1753.jpg', lg: 'gallery/marginalia/2024/2024-01-06_1753.jpg', at: 'Beihai', tall: true },
        { src: 'gallery/marginalia/2024/2024-01-06_1800.jpg', lg: 'gallery/marginalia/2024/2024-01-06_1800.jpg', cap: '带崽儿追日落成功', at: 'Beihai', tall: true },
      ] },
    { place: 'orlando',
      route: ['cvg', 'orlando', 'cvg'], by: 'air', from: '2024-03',
      photos: [
        { src: 'gallery/travels/2024-orlando-01-sm.jpg', lg: 'gallery/travels/2024-orlando-01.jpg', at: 'Universal Orlando' },
        { src: 'gallery/travels/2024-orlando-02-sm.jpg', lg: 'gallery/travels/2024-orlando-02.jpg', at: 'Orlando', tall: true },
        { src: 'gallery/travels/2024-orlando-03-sm.jpg', lg: 'gallery/travels/2024-orlando-03.jpg', at: 'EPCOT', tall: true },
        { src: 'gallery/travels/2024-orlando-04-sm.jpg', lg: 'gallery/travels/2024-orlando-04.jpg', at: 'EPCOT', tall: true },
      ] },
    { place: 'newhaven',
      route: ['oxford', 'pittsburgh', 'newyork', 'newhaven', 'oxford'], by: 'road', from: '2024-06-21', to: '2024-06-25',
      photos: [
        { src: 'gallery/travels/2024-northeast-01-sm.jpg', lg: 'gallery/travels/2024-northeast-01.jpg', cap: 'Pittsburgh', at: 'Carnegie Mellon University, Pittsburgh', tall: true },
        { src: 'gallery/travels/2024-northeast-02-sm.jpg', lg: 'gallery/travels/2024-northeast-02.jpg', cap: 'New York', at: 'Manhattan, New York', tall: true },
        { src: 'gallery/travels/2024-northeast-03-sm.jpg', lg: 'gallery/travels/2024-northeast-03.jpg', cap: 'New York', at: 'The Met, New York', tall: true },
      ] },
    { place: 'boston',
      route: ['cvg', 'boston', 'cvg'], by: 'air', from: '2024-11-27',
      photos: [
        { src: 'gallery/travels/2024-boston-01-sm.jpg', lg: 'gallery/travels/2024-boston-01.jpg', cap: '从MFA出来就蹲在地铁上了', at: 'Boston', tall: true },
        { src: 'gallery/travels/2024-boston-02-sm.jpg', lg: 'gallery/travels/2024-boston-02.jpg', cap: '小向推荐的餐厅', at: 'Izakaya Ittoku, Cambridge', tall: true },
      ] },
    { place: 'atlanta',
      route: ['oxford', 'winstonsalem', 'southcarolina', 'atlanta', 'alabama', 'tennessee', 'kentucky', 'bloomington', 'oxford'], by: 'road', from: '2024-12-22',
      note: '再次感慨2098这张专跟公路旅行的适配程度',
      photos: [
        { src: 'gallery/travels/2024-south-01-sm.jpg', lg: 'gallery/travels/2024-south-01.jpg', at: 'Kin No Tori Ramen Bar, Atlanta' },
        { src: 'gallery/travels/2024-south-02-sm.jpg', lg: 'gallery/travels/2024-south-02.jpg', cap: '这个mochi奶茶非常非常非常好喝', at: 'Atlanta', tall: true },
        { src: 'gallery/travels/2024-south-03-sm.jpg', lg: 'gallery/travels/2024-south-03.jpg', cap: '真寂静岭啊 · 26 Dec', at: 'Tennessee', tall: true },
      ] },
    { place: 'sanjose',
      route: ['cvg', 'sanjose', 'cvg'], by: 'air', from: '2025-01-21', to: '2025-01-26' },
    { place: 'newyork',
      route: ['cvg', 'newyork', 'cvg'], by: 'air', from: '2025-02',
      photos: [
        { src: 'gallery/travels/2025-newyork-01-sm.jpg', lg: 'gallery/travels/2025-newyork-01.jpg', cap: '好吃爱吃但真的太撑了（。', at: 'BM, New York', tall: true },
        { src: 'gallery/travels/2025-newyork-02-sm.jpg', lg: 'gallery/travels/2025-newyork-02.jpg', cap: '来看星月夜但没有拍星月夜，跑去拍了旁边的莎乐美。', at: 'Museum of Modern Art, New York', tall: true },
        { src: 'gallery/travels/2025-newyork-03-sm.jpg', lg: 'gallery/travels/2025-newyork-03.jpg', at: 'Museum of Modern Art, New York' },
        { src: 'gallery/travels/2025-newyork-04-sm.jpg', lg: 'gallery/travels/2025-newyork-04.jpg', at: 'Museum of Modern Art, New York' },
        { src: 'gallery/travels/2025-newyork-05-sm.jpg', lg: 'gallery/travels/2025-newyork-05.jpg', at: 'Museum of Modern Art, New York' },
      ] },
    { place: 'ithaca',
      route: ['cvg', 'newyork', 'ithaca', 'newyork', 'cvg'], by: 'air', from: '2025-03',
      photos: [
        { src: 'gallery/travels/2025-ithaca-01-sm.jpg', lg: 'gallery/travels/2025-ithaca-01.jpg', at: 'Ithaca' },
      ] },
    { place: 'chicago',
      route: ['oxford', 'chicago', 'oxford'], by: 'road', from: '2025-03-08', to: '2025-03-09' },
    { place: 'boston',
      route: ['cvg', 'boston', 'cvg'], by: 'air', from: '2025-04',
      photos: [
        { src: 'gallery/travels/2025-boston-01-sm.jpg', lg: 'gallery/travels/2025-boston-01.jpg', at: 'Brattle Book Shop, Boston', tall: true },
        { src: 'gallery/travels/2025-boston-02-sm.jpg', lg: 'gallery/travels/2025-boston-02.jpg', at: 'Izakaya Ittoku, Cambridge' },
      ] },
    { place: 'yellowstone',
      route: ['oxford', 'bloomington', 'indianapolis', 'chicago', 'madison', 'stpaul', 'northdakota', 'rosebud', 'billings', 'yellowstone', 'denver', 'kansas', 'stlouis', 'oxford'], by: 'road', from: '2025-05-17',
      shots: 'gallery/travels/2025-west-',
      log: [
        { on: '17 May', at: 'Bloomington', say: '西行第一站，回到了去年南行的最后一站。', pics: ['55', '56', '57', '58'] },
        { on: '18 May', at: 'Indianapolis → Chicago', say: '陈宇洋再不回我微信我人要到Madison了✊\n好好好Indianapolis开到芝加哥开了四个小时好好好\n好好好陈宇洋十天前就回国了好好好' },
        { on: '18 May', at: 'Chicago', say: '吃到蹄花了，想念冬仔三秒钟。', pics: ['59'] },
        { on: '19 May', at: 'Chicago', say: '回国了属于是\n本人和陈某两个人在海底捞点了二百多刀并且全吃完了。。牛逼\n别吃了好吗孩子回家吧好吗\n四盘肉一盘牛肚黄喉鸭肠拼盘一盘虾滑一盘海鲜拼盘一份小酥肉一份贡菜一份油条一份冻豆腐一份蛋饺，我们全吃完了。。\n甚至又吃了一个冰淇淋。\n李长歌你有点太能吃了李长歌', pics: ['60'] },
        { on: '20 May', at: 'Art Institute of Chicago', pics: ['32', '33', '34', '35'] },
        { on: '20 May', at: 'Art Institute of Chicago', say: 'Frida这个厅的打光让人绝望\n嘉庆的审美也让人绝望', pics: ['36', '37', '38', '39', '40', '41', '42', '43', '44'] },
        { on: '20 May', at: 'Madison', say: '吃崔崔推荐的餐厅\n好吃爱吃', pics: ['31'] },
        { on: '21 May', at: 'St. Paul', say: '已经到圣保罗了才发现带了相机带了云台但没带快拆板\n幸好昨天陈某买了个GoPro' },
        { on: '21 May', at: 'Master Noodle, St. Paul', say: '好好好\n对焦对哪儿去了小姐姐。。\n我的眼镜再配不好我真的要变瞎子了', pics: ['45'] },
        { on: '21 May', at: 'Cathedral of St Paul', say: '买到了很好很好的意大利甜品', pics: ['46', '47', '48', '49', '50', '51', '52', '53', '54'] },
        { on: '21 May', at: 'St. Paul', say: '朋友：这是蘑菇吗\n我：好像是棉花\n我：不对，是那种隔热的泡沫\n朋友：好牛', pics: ['28'] },
        { on: '22 May', at: 'Rosebud', say: '黑云压境', pics: ['25'] },
        { on: '23 May', at: 'Billings', say: '年纪大了吃巴西烤肉吃不完一轮', pics: ['29', '30'] },
        { on: '24 May', at: 'Yellowstone', say: '刚去old faithful就碰上喷发了，非常幸运。。\n取景器里的世界真的很漂亮', pics: ['07', '08', '09', '10', '11', '12', '13', '14', '15'] },
        { on: '24 May', at: 'Yellowstone', say: '上次搭帐篷还是和关关\n陈某太过羸弱插不动地钉，旁边营区的哥们儿看不下去了给了块大石头', pics: ['06'] },
        { on: '25 May', at: 'Yellowstone', say: '是桥梁，而不是目的。', pics: ['16', '17', '18', '19', '20', '21', '22', '23', '24'] },
        { on: '25 May', at: 'Mammoth Hot Springs', say: '陈某要去看mammoth spring, 而本人因为下午爬了lower falls已经被吓死所以拒绝再爬山，于是陈某独自前往，但是陈某不会看地图，步行一个半小时途径三个停车场后又无奈原路返回，找到本人开始痛哭流涕。\n本人：为什么有人下了离线地图但不会看？' },
        { on: '26 May', at: 'On the road', say: 'Midwest真是十年如一日得荒凉……', pics: ['03'] },
        { on: '26 May', at: 'Tasty Pot, Denver', say: '本人今天一定要去美甲……', pics: ['04'] },
        { on: '26 May', at: 'Denver', say: '突然意识到过去两年真的是除德州缅因以外的地方都去过了\n等什么时候能离开这里了我就去记录战争\n虽然一直没放假但是也一直在路上……真奇怪' },
        { on: '26 May', at: 'On the road', say: '在加油站打野打到好东西了\n谁懂一个印着粉色princess且车头还是蓝色的卡车的含金量', pics: ['05'] },
      ],
      photos: [
        { src: 'gallery/travels/2025-west-old-faithful-sm.jpg', lg: 'gallery/marginalia/2025/2025-05-29_1732.mp4', cap: 'Old Faithful', at: 'Yellowstone' },
      ] },
    { place: 'ithaca', by: '', from: '2025-07' },
    { place: 'seattle',
      route: ['cvg', 'washington', 'seattle', 'sanjose', 'halfmoonbay', 'sanjose', 'monterey', 'santabarbara', 'losangeles'], by: ['air', 'air', 'rail', 'road', 'road', 'rail', 'rail', 'rail'], from: '2025-07-18',
      shots: 'gallery/travels/2025-starlight-',
      log: [
        { on: '19 Jul', at: 'Metro, Washington, D.C.', say: '真的是非常冷峻的建筑\n朋友：宏伟和严峻的感觉\n我：Brutalism\n朋友：设计师和你一样，都是（你自己填）\n我：Brutalists\n朋友：像汽车轮胎', pics: ['01'] },
        { on: '20 Jul', at: 'Washington, D.C.', say: '今天的心情是could you please just shut the fuck up以及there ain’t a best one but always a better one以及但我真的是这个世界上最好的人类之一', pics: ['02', '03', '04', '05', '06', '07', '08', '09'] },
        { on: '22 Jul', at: 'Seattle-Tacoma International Airport', say: '从华盛顿的capitol hill到华盛顿的capitol hill属于是', pics: ['10', '11'] },
        { on: '23 Jul', at: 'Haidilao, Seattle', say: '笑死了谁落地拖着行李箱就来吃海底捞\n朋友：国内外海底捞味道一样不\n我：差不多！\n朋友：还以为你回国了\n我：回不去呀😭😭😭😭', pics: ['12'] },
        { on: '23 Jul', at: 'Seattle', say: '张国荣是世界上最好的小猫\n朋友：好喜欢\n我：鹅之家\n朋友：过这么滋润\n我：我朋友的家啦', pics: ['13', '14', '15', '16', '17', '18', '19'] },
        { on: '24 Jul', at: 'Lynnwood', say: '是谁GERD连吐三天😄\n俺真的不中了😄\n本人已经从几年前的吃完饭一俩小时开吐发展为现在吃到一半就得开始吐哈😄', pics: ['20'] },
        { on: '25 Jul', at: 'Moontree Asian Tapas, Seattle', say: '毫赤\n没有Tenji毫赤', pics: ['21', '22', '23'] },
        { on: '26 Jul', at: 'King Street Station, Seattle', say: '出发！', pics: ['24'] },
        { on: '26 Jul', at: 'Clackamas', pics: ['25'] },
        { on: '26 Jul', at: 'On the Coast Starlight', say: '好漂亮(˶‾᷄ ⁻̫ ‾᷅˵)', pics: ['26', '27', '28'] },
        { on: '27 Jul', at: 'Mikiya Wagyu Shabu House, Santa Clara', say: '兜兜转转半年又回来了属于是\n火车延点半小时，但餐厅十一点半才开门，于是一切都变得刚刚好。\n上次来吃这家和牛放题的时候超级难过啊啊啊啊啊啊这次终于可以好好吃饭\n陈某又花了八伯多块订酒店并宣称让她看看到底凭什么这么贵，来了以后发现这里在办老爹车fest封路了，于是哥们儿被迫瘸着腿背着包拎着箱子开始爬坡😜\n本人：你知道吗，我订民宿花了115.43\n朋友：哈哈哈哈哈哈哈哈哈哈这家我也吃过！！\n我：完全是轨迹交错', pics: ['29', '30', '31'] },
        { on: '27 Jul', at: 'California', say: '我会在每次吃到寿喜烧时想起陈欣庚✊', pics: ['32'] },
        { on: '27 Jul', at: 'Half Moon Bay State Beach', say: '距离黄黄给我分享这首歌竟然已经过去七年了吗\n朋友：😭\n我：岁月如梭。。', pics: ['33', '34'] },
        { on: '27 Jul', at: 'Half Moon Bay', say: '不轨武装分子想要打劫我幸好我眼疾手快及时打开手机录像逃过一劫\n朋友：为什么你有手持相机云台\n我：完全手稳哈', pics: ['gull.mp4'] },
        { on: '27 Jul', at: 'Half Moon Bay', say: '宝宝你为什么长青春痘\n好多鸟啊但我相机放酒店了😆😆😆\n朋友：呜呜鸟嘴\n朋友：但是它下蛋啊\n我：哈哈哈哈哈哈哈我不知道它有没有下蛋\n朋友：=-=你可以理解为：虽然它没有激素导致长青春痘，但是它受激素影响下蛋。😂我在做啥，解释我的脑回路嘛😂\n朋友：哈哈哈哈哈哈哈可爱', pics: ['gull-sitting.mp4'] },
        { on: '27 Jul', at: 'Half Moon Bay', say: '临近七点还是乌云笼罩，我担心看不到日落，于是开始向雍和宫昭觉寺广仁寺慈恩寺兴善寺净业寺等等发愿，表示信女愿单身十年换这片乌云消散，最终成功求开了一道天光。', pics: ['58', '59'] },
        { on: '28 Jul', at: 'San Jose', say: '谁懂\n感觉是在地狱游荡了十几个轮回后发现了一件前世遗留之物\n上次喝到婴儿肥还是上次\n朋友：woc 我爸就很喜欢这个人\n我：这个真的好喝\n朋友：第一次喝还是南京总统府边上那个人开的店，正好十年前', pics: ['35'] },
        { on: '28 Jul', at: 'Serious Dumpling, San Jose', say: '毫赤', pics: ['36'] },
        { on: '28 Jul', at: 'Gate of Heaven Cemetery, Cupertino', say: '明慧毓秀，贞毅高华。\n今天天气好好哦，就是爬山好累(#`′)', pics: ['37'] },
        { on: '29 Jul', at: 'Monterey', pics: ['38'] },
        { on: '29 Jul', at: 'On the train', say: '好漂亮的光\n我脸怎么这么大。\n朋友：确实大\n我：？\n朋友：你也说我过 还给你了\n我：小鼻子小眼睛小肚鸡肠', pics: ['39'] },
        { on: '29 Jul', at: 'Point Conception', say: '真的好漂亮\n朋友：这哪啊\n我：应该叫point conception', pics: ['point-conception.mp4'] },
        { on: '29 Jul', at: 'On the train', pics: ['hills.mp4'] },
        { on: '29 Jul', at: 'On the train', say: '下次来应该开diesel', pics: ['diesel.mp4'] },
        { on: '30 Jul', at: 'Toma Restaurant & Bar, Santa Barbara', say: '毫赤', pics: ['40', '41', '42', '43', '44', '45'] },
        { on: '30 Jul', at: 'Hidden Valley Park, Santa Barbara', say: '“那是一道女娲炼石也无法弥补的天裂。”\n——白先勇《树犹如此》', pics: ['46'] },
        { on: '30 Jul', at: 'Alessia Patisserie & Cafe, Santa Barbara', say: '毫赤\n朋友：好吃的东西太多了\n我：我到处吃', pics: ['47'] },
        { on: '30 Jul', at: 'S B Craft Ramen, Santa Barbara', say: '这个也毫赤', pics: ['48', '49', '50', '51'] },
        { on: '30 Jul', say: '为什么会是又是总是sunnongdan\n意识到我第一次在la吃sunnongdan的时候翟师才十三岁哈。不想活了为什么我这么老了。' },
        { on: '30 Jul', at: 'Nonstop Sushi & Sake Bar, Los Angeles', say: '这个是今天最毫赤的', pics: ['52', '53'] },
        { on: '31 Jul', at: 'A Day with David Bowie, Los Angeles', say: '94‘', pics: ['54', '55'] },
        { on: '31 Jul', at: 'Pacific Catch, Los Angeles', say: '一般毫赤', pics: ['56', '57'] },
        { on: '1 Aug', at: 'Saijo, Los Angeles', say: '毫赤', pics: ['60', '61', '62', '63', '64', '65', '66', '67', '68'] },
      ] },
    { place: 'madison', from: '2025-10-18', note: '深刻体会着见一面少一面的人生',
      photos: [
        { src: 'gallery/marginalia/2025/2025-10-18_2014_1.jpg', lg: 'gallery/marginalia/2025/2025-10-18_2014_1.jpg', at: 'Wisconsin Alumni Association, Madison', tall: true },
      ] },
    { place: 'losangeles', from: '2025-12-13',
      photos: [
        { src: 'gallery/marginalia/2025/2025-12-13_0409.jpg', lg: 'gallery/marginalia/2025/2025-12-13_0409.jpg', cap: '嘿嘿嘿嘿见到pp了', at: 'USC Hotel, Los Angeles' },
      ] },
    { place: 'kona',
      route: ['cvg', 'seattle', 'kona', 'keaau', 'hilo', 'honolulu', 'minneapolis', 'cvg'], by: ['air', 'air', 'road', 'road', 'air', 'air', 'air'], from: '2026-06-17', to: '2026-06-23',
      shots: 'gallery/travels/2026-hawaii-',
      log: [
        { on: '17 Jun', at: 'Seattle', say: '小作文没憋出来，但是已经在西雅图了。\n我：没关系我还可以在去大岛的路上憋' },
        { on: '17 Jun', at: 'Din Tai Fung, Seattle', say: '为啥每次来西雅图都在吃鼎泰丰。。\n朋友：想吃\n我：吃', pics: ['01'] },
        { on: '17 Jun', at: 'Big Island', say: '我天感觉我一落地海岛整个人气色都变好了' },
        { on: '17 Jun', at: 'My Hawaii Hostel', say: '刚进来就被塞了个菠萝。。', pics: ['02'] },
        { on: '18 Jun', at: 'Big Island', say: '啥意思\n我：这是一只小瞎子', pics: ['03', '04'] },
        { on: '18 Jun', at: 'Big Island', say: '我靠人生第一次涂防晒霜为啥这玩意儿又黏腻又觉得拔干啊' },
        { on: '18 Jun', at: 'Punaluʻu Black Sand Beach', say: '这真的很阴啊兄弟', pics: ['05'] },
        { on: '18 Jun', at: 'Big Island', say: '好', pics: ['06'] },
        { on: '18 Jun', at: 'Big Island', say: '想到st Barbara了', pics: ['07', '08', '09', '10'] },
        { on: '18 Jun', at: 'Big Island', say: '爽！', pics: ['11'] },
        { on: '18 Jun', at: 'Big Island', pics: ['12', '13', '14', '15', '16', '17', '18', '19', '20'] },
        { on: '19 Jun', at: 'Big Island', say: '两个发现：\n1. 好像年纪大了以后真的住不了青旅了，睡了一晚上铺后仓皇逃窜至临时找的Airbnb;\n2. 夏威夷人也吃酸嘢。\n我：3. 他们会把成串的菊花放在冰箱里作为空气清新剂使用，还挺好闻的……\n我：4. 本人在超市便当区精挑细选最终购入一碗蔬菜炒面的时候我意识到了什么。', pics: ['21'] },
        { on: '19 Jun', at: 'Big Island', say: '开到south point的时候突然意识到：这可能是我过去几年与未来几年里能抵达的最南端了。\n我：但其实并没有人真的想生活在南方……在此地户外行动十分钟以上我就会呼吸不畅。' },
        { on: '19 Jun', at: 'Big Island', say: '感觉在海岛上生活穿泳衣比穿其它衣服更加方便舒适，随时随地冷水搓洗泡一下拧干就好了。' },
        { on: '19 Jun', at: 'Big Island', say: '吃着吃着就笑出声来了', pics: ['22'] },
        { on: '19 Jun', at: 'Big Island', say: '扣1支持主播明天去海边看日出' },
        { on: '19 Jun', at: 'Big Island', say: '香死了。。', pics: ['23'] },
        { on: '20 Jun', at: 'Hawaiian Paradise Park', say: '彳亍\n我：此地竟然叫Hawaiian paradise……确实很paradise', pics: ['24'] },
        { on: '20 Jun', at: 'Big Island', say: '两天开了四百迈🐧\n我：路上蛮多地方还挺好看的……可惜没法拍' },
        { on: '20 Jun', at: 'Big Island', say: '记录一下……经历了人生第一场事故，没有伤亡，不小心把餐厅停车场的bollard撞坏了一根，餐厅老板还安慰了我半天……\n我：私密马赛这位哦吉桑……' },
        { on: '20 Jun', at: 'Big Island', say: '房东的妈妈给我狂塞冰淇淋和玛芬', pics: ['25'] },
        { on: '20 Jun', at: 'Big Island', pics: ['26'] },
        { on: '21 Jun', at: 'Hilo', say: '哦买噶此地的dt看起来竟然和dtla不相上下\n我：下午五点来觅食给我吓半死' },
        { on: '21 Jun', at: 'Hilo', say: '跑去市区打野，啥也没捞上，只能去超市整了点儿零食回来。这个金枪鱼是我这辈子吃过最好吃的金枪鱼，难以想象这个部位竟然完全没有血味酸味而且q得像果冻。\n我：此地开去市区半小时，开去火山也半小时……\n我：还有房东的妈妈给我留了一杯西瓜汁', pics: ['27'] },
        { on: '21 Jun', at: 'Big Island', say: '这北斗七星也太低了我天我感觉伸手就能抓到\n朋友：看看\n我：拍不清，没带三脚架' },
        { on: '22 Jun', at: 'Big Island', say: '许愿能养活', pics: ['28'] },
        { on: '22 Jun', at: 'Hawaii', say: '哦买噶突然意识到我从檀香山回美东和飞到霓虹所需时间是几乎一样的\n我：要是2024年以前任何时刻的我都会立刻飞京都嗯嗯嗯嗯嗯\n朋友：为什么现在不！\n我：老了' },
        { on: '22 Jun', at: 'On the plane', say: '这趟航班上WiFi不知道为什么动不动拉闸……本人秉持着有啥读啥的原则一会儿看简中一会儿看繁中一会儿看英文一会儿看德文……感觉自己像个语言模型……\n我：啥时候我才能够流畅自如地阅读德文……\n我：而且我发现我现在哪怕是读简中也没法读大片大片不分段的文字了……' },
      ] },
  ];

  // Postmark inks: [on paper, on the night map]. One per trip, in turn.
  const INKS = [
    ['#C4005A', '#FF2E88'], ['#0B6FB8', '#00F0FF'], ['#0E0E10', '#F3F1EA'],
    ['#C8410B', '#FF9A2E'], ['#5B34C9', '#B58CFF'], ['#0B7F56', '#3DDC97'],
  ];
  const BY = {
    air:  'By air',
    rail: 'By rail',
    road: 'By road',
    sea:  'By sea',
  };

  // ─── Small helpers ───
  const SVGNS = 'http://www.w3.org/2000/svg';
  const el = (tag, cls, text) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  };
  const svgEl = (tag, attrs) => {
    const n = document.createElementNS(SVGNS, tag);
    if (attrs) Object.keys(attrs).forEach((k) => n.setAttribute(k, attrs[k]));
    return n;
  };
  const root = document.documentElement;
  const calm = () => root.dataset.motion === 'reduce';
  const MONTHS = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC'];
  const parse = (s) => {
    const m = /^(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?$/.exec(s || '');
    return m ? { y: +m[1], m: m[2] ? +m[2] : 0, d: m[3] ? +m[3] : 0 } : null;
  };
  const dm = (p) => [p.d || '', p.m ? MONTHS[p.m - 1] : ''].filter(Boolean).join(' ');
  // The heading of a page is only the month: 'December 2024' · '2024'
  const MONTH = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  const roughly = (t) => { const a = parse(t.from); return a ? [a.m ? MONTH[a.m - 1] : t.season || '', a.y].filter(Boolean).join(' ') : ''; };
  // '16–19 JUL 2021' · '30 JUL – 2 AUG 2021' · 'MAR 2024' · '2024'
  function when(t) {
    const a = parse(t.from), b = parse(t.to);
    if (!a) return '';
    const one = [dm(a) || (t.season || '').toUpperCase(), a.y].filter(Boolean).join(' ');
    if (!b || t.to === t.from) return one;
    if (a.y !== b.y) return `${one} – ${[dm(b), b.y].filter(Boolean).join(' ')}`;
    if (a.m === b.m && a.d && b.d) return `${a.d}–${b.d} ${MONTHS[a.m - 1]} ${a.y}`;
    return `${dm(a)} – ${dm(b)} ${a.y}`;
  }
  const placeName = (p) => (p.zh ? `${p.zh} · ${p.name}` : p.name);

  // ─── Geometry: Equal Earth projection, centred on CENTER ───
  const W = 1000, D2R = Math.PI / 180;
  const A1 = 1.340264, A2 = -0.081106, A3 = 0.000893, A4 = 0.003796, M = Math.sqrt(3) / 2;
  const S = W / (2 * Math.PI / (M * A1));
  const H = 2 * 1.31737 * S;
  const wrap = (l) => ((((l + 180) % 360) + 360) % 360) - 180;       // → [-180, 180)
  // `lr` is longitude already measured from CENTER.
  function project(lr, lat) {
    const t = Math.asin(M * Math.sin(lat * D2R)), t2 = t * t, t6 = t2 * t2 * t2;
    const x = (lr * D2R) * Math.cos(t) / (M * (A1 + 3 * A2 * t2 + t6 * (7 * A3 + 9 * A4 * t2)));
    const y = t * (A1 + A2 * t2 + t6 * (A3 + A4 * t2));
    return [W / 2 + x * S, H / 2 - y * S];
  }
  const xy = (place) => project(wrap(place.at[1] - CENTER), place.at[0]);
  const f2 = (n) => n.toFixed(2);
  const toPath = (pts, close) => {
    let d = '';
    for (let i = 0; i < pts.length; i++) {
      const p = project(pts[i][0], pts[i][1]);
      d += (i ? 'L' : 'M') + f2(p[0]) + ' ' + f2(p[1]);
    }
    return d + (close ? 'Z' : '');
  };

  // A line of [lon, lat] points → pieces in map longitude, broken where it runs off one edge and back in the other.
  function cutLine(pts) {
    const out = [];
    let cur = [], prev = null;
    for (let i = 0; i < pts.length; i++) {
      const p = [wrap(pts[i][0] - CENTER), pts[i][1]];
      if (prev && Math.abs(p[0] - prev[0]) > 180) {
        const sgn = prev[0] > 0 ? 1 : -1;
        const t = (180 * sgn - prev[0]) / (p[0] + 360 * sgn - prev[0]);
        const lat = prev[1] + t * (p[1] - prev[1]);
        cur.push([180 * sgn, lat]);
        out.push(cur);
        cur = [[-180 * sgn, lat]];
      }
      cur.push(p);
      prev = p;
    }
    out.push(cur);
    return out;
  }
  // Points down (or up) the map's edge, so a cut polygon closes along the curved edge rather than across it.
  function alongEdge(lon, a, b) {
    const pts = [], n = Math.max(1, Math.ceil(Math.abs(b - a) / 2));
    for (let i = 0; i <= n; i++) pts.push([lon, a + (b - a) * (i / n)]);
    return pts;
  }
  // A closed ring → one or more closed rings that stay inside the map.
  function cutRing(ring) {
    const pieces = cutLine(ring);
    if (pieces.length === 1) return pieces;
    pieces[0] = pieces.pop().concat(pieces[0].slice(1));     // the ring started mid-piece
    return pieces.map((pc) => {
      const s = pc[0], e = pc[pc.length - 1];
      if ((s[0] > 0) === (e[0] > 0)) return pc.concat(alongEdge(e[0], e[1], s[1]));
      const pole = (s[1] + e[1]) / 2 < 0 ? -90 : 90;         // it wraps the whole map: close around the pole
      return pc.concat(alongEdge(e[0], e[1], pole), alongEdge(s[0], pole, s[1]));
    });
  }

  // Great circle between two places: the points along it, and its length.
  function greatCircle(a, b) {
    const v = (p) => {
      const la = p.at[0] * D2R, lo = p.at[1] * D2R;
      return [Math.cos(la) * Math.cos(lo), Math.cos(la) * Math.sin(lo), Math.sin(la)];
    };
    const A = v(a), B = v(b);
    const dot = Math.max(-1, Math.min(1, A[0] * B[0] + A[1] * B[1] + A[2] * B[2]));
    const ang = Math.acos(dot);
    if (ang < 1e-9) return { pts: [[a.at[1], a.at[0]]], km: 0 };
    const n = Math.max(2, Math.ceil(ang / D2R)), pts = [];
    for (let i = 0; i <= n; i++) {
      const f = i / n, s1 = Math.sin((1 - f) * ang) / Math.sin(ang), s2 = Math.sin(f * ang) / Math.sin(ang);
      const x = s1 * A[0] + s2 * B[0], y = s1 * A[1] + s2 * B[1], z = s1 * A[2] + s2 * B[2];
      pts.push([Math.atan2(y, x) / D2R, Math.atan2(z, Math.hypot(x, y)) / D2R]);
    }
    return { pts, km: ang * 6371 };
  }

  // ─── Trips, worked out once ───
  const trips = TRIPS
    .filter((t) => PLACES[t.place])
    .slice()
    .sort((a, b) => (a.sort || a.from || '').localeCompare(b.sort || b.from || ''))      // oldest first, to number them
    .map((t, i) => {
      const keys = (t.route && t.route.length ? t.route : [t.place]).filter((k) => PLACES[k]);
      const legs = [];
      for (let j = 1; j < keys.length; j++) legs.push(greatCircle(PLACES[keys[j - 1]], PLACES[keys[j]]));
      return Object.assign({}, t, {
        id: `trip-${t.from || 'undated'}-${t.place}`,
        no: i + 1,
        ink: INKS[i % INKS.length],
        by: keys.slice(1).map((_, j) => { const m = Array.isArray(t.by) ? t.by[j] : t.by; return m === '' || BY[m] ? m : 'air'; }),
        keys,
        legs,
        km: Math.round(legs.reduce((s, l) => s + l.km, 0)),
        main: PLACES[t.place],
      });
    })
    .reverse();                                                       // newest first on the page
  const visited = [...new Set(trips.flatMap((t) => t.keys).concat(ELSEWHERE))];
  const byId = (id) => trips.find((t) => t.id === id);
  const km = (n) => n.toLocaleString('en-US');

  // ─── Postmark: a picture of the place (drawn in postmarks.js), its name, the day, and cancel lines ───
  let uid = 0;
  function postmark(t) {
    const { MARKS, EDGES, TAILS } = window.POSTMARKS;
    const n = ++uid, p = t.main, d = parse(t.from), day = d ? [dm(d) || (t.season || '').toUpperCase(), d.y].filter(Boolean).join(' ') : '';
    const m = MARKS[`${t.place}@${t.from}`] || MARKS[t.place] || { edge: 'round', tail: 'sea', art: '' }, e = EDGES[m.edge];
    const name = p.name.toUpperCase(), han = p.zh || '';
    const svg = svgEl('svg', { viewBox: '0 0 210 140', class: 'postmark', 'aria-hidden': 'true', focusable: 'false' });
    const rim = (id, r, text) => `<path id="pm-${id}${n}" d="${id === 't' ? `M${70 - r} 70A${r} ${r} 0 0 1 ${70 + r} 70` : `M${70 - r} 70A${r} ${r} 0 0 0 ${70 + r} 70`}" fill="none"/><text class="pm-rim"><textPath href="#pm-${id}${n}" startOffset="50%" text-anchor="middle">${text}</textPath></text>`;
    svg.innerHTML = e.rim
      ? `<clipPath id="pm-c${n}"><circle cx="70" cy="70" r="47"/></clipPath><path class="l" stroke-width="2.6" d="${e.d}"/><circle class="l" stroke-width="1.4" cx="70" cy="70" r="47"/><g clip-path="url(#pm-c${n})">${m.art}</g>${rim('t', 50.5, name)}${rim('b', 57.8, [day, han && `<tspan class="pm-zh">${han}</tspan>`].filter(Boolean).join(' '))}`
      : `<clipPath id="pm-c${n}"><path d="${e.d}"/></clipPath><g clip-path="url(#pm-c${n})">${m.art}<path class="p" d="M0 ${e.band}H140V140H0Z"/><path class="k" d="M0 ${e.band}H140V${e.band + 17}H0Z"/></g><path class="l" stroke-width="2.6" d="${e.d}"/><text class="pm-name" x="70" y="${e.band + 12.2}" text-anchor="middle">${name}${han && ` <tspan class="pm-zh">${han}</tspan>`}</text><text class="pm-date" x="70" y="${e.band + 28.5}" text-anchor="middle">${day}</text>`;
    svg.innerHTML += `${e.out || ''}<g class="pm-tail">${TAILS[m.tail] || ''}</g>`;
    return svg;
  }
  const inked = (node, t) => {
    node.style.setProperty('--tk', t.ink[0]);
    node.style.setProperty('--tk-n', t.ink[1]);
    return node;
  };

  // ─── Gallery: a souvenir magnet for every trip, on two fridge doors. Press one and it does its trick; the tag under it
  //     opens the trip on the travels page. With a mouse they can also be picked up and stuck somewhere else. ───
  const fridge = document.getElementById('fridge');
  if (fridge) {
    const doors = [...fridge.querySelectorAll('.fr-door')], stuck = [];
    // Each trip's own magnet, then those of its stops; the places without a date come last
    trips.forEach((t) => {
      stuck.push({ t, place: t.place, art: window.MAGNETS[`${t.place}@${t.from}`] || window.MAGNETS[t.place] });
      t.keys.slice().reverse().forEach((k) => { if (k !== t.place && window.MAGNETS[k] && !trips.some((x) => x.place === k)) stuck.push({ t, place: k, art: window.MAGNETS[k] }); });
    });
    ELSEWHERE.forEach((k) => { if (!trips.some((t) => t.keys.includes(k))) stuck.push({ place: k, art: window.MAGNETS[k] }); });
    // One of each: the same magnet is never bought twice
    const once = new Set(), kept = stuck.filter(({ art }) => art && !once.has(art) && once.add(art));
    stuck.splice(0, stuck.length, ...kept);
    const first = Math.round(stuck.length * 0.45);
    const TILT = [-6, 4, -2, 7, -4, 2, -8, 5, 0, -3, 6];
    stuck.forEach(({ t, place, art: m }, i) => {
      if (!m) return;
      const name = PLACES[place].name;
      const li = el('li', 'mg'), toy = el('button', 'mg-toy'), tag = el('a', 'mg-tag', (t && when(t)) || 'On the map');
      li.dataset.place = place;
      li.style.setProperty('--w', m.box[0]);
      li.style.setProperty('--tilt', `${TILT[i % TILT.length]}deg`);
      li.style.setProperty('--drop', `${(i * 7) % 5 * 4 - 8}px`);
      toy.type = 'button';
      toy.setAttribute('aria-label', `${name} magnet: press to play`);
      tag.href = `${fridge.dataset.href || 'travels.html'}#${t ? t.id : `at-${place}`}`;
      tag.draggable = false;
      tag.setAttribute('aria-label', t ? `Open the trip: ${[name, when(t)].filter(Boolean).join(', ')}` : `${name}: show it on the map`);
      const svg = svgEl('svg', { viewBox: `0 0 ${m.box[0]} ${m.box[1]}`, 'aria-hidden': 'true', focusable: 'false' });
      svg.innerHTML = `<g filter="url(#mg-cast)">${m.art}</g>`;
      toy.append(svg);
      li.append(toy, tag);
      li.dataset.step = 0;
      let turns = 0;
      li._play = () => {
        turns += 1;
        li.style.setProperty('--turn', turns * 405);
        li.dataset.step = turns % (m.steps || 1);
        li.classList.toggle('is-on');
        li.classList.remove('is-go');
        void li.offsetWidth;                                           // so that the once-only movements start again
        li.classList.add('is-go');
      };
      toy.addEventListener('click', () => {
        fridge.querySelectorAll('.mg.is-open').forEach((x) => x !== li && x.classList.remove('is-open'));
        li.classList.add('is-open');
        li._play();
      });
      // Keep the tag on the fridge
      const inside = () => {
        tag.style.setProperty('--nudge', '0px');
        const f = fridge.getBoundingClientRect(), g = tag.getBoundingClientRect();
        tag.style.setProperty('--nudge', `${Math.max(0, f.left + 12 - g.left) - Math.max(0, g.right - f.right + 12)}px`);
      };
      ['pointerenter', 'focusin', 'click'].forEach((k) => li.addEventListener(k, inside));
      doors[i < first ? 0 : 1].append(li);
    });
    const metal = svgEl('svg', { class: 'mg-metal', width: 0, height: 0, 'aria-hidden': 'true', focusable: 'false' });
    metal.innerHTML = window.MAGNET_METAL;
    fridge.append(metal);
    let held = null, top = 1;
    fridge.addEventListener('pointerdown', (e) => {
      const it = e.target.closest('.mg');
      if (!it || e.button || e.pointerType === 'touch') return;
      const r = it.getBoundingClientRect(), f = fridge.getBoundingClientRect();
      held = { it, id: e.pointerId, x: e.clientX, y: e.clientY, x0: it._x || 0, y0: it._y || 0, moved: false,
        min: [f.left - r.left, f.top - r.top], max: [f.right - r.right, f.bottom - r.bottom] };
    });
    window.addEventListener('pointermove', (e) => {
      if (!held || e.pointerId !== held.id) return;
      const h = held, dx = e.clientX - h.x, dy = e.clientY - h.y;
      if (!h.moved && Math.hypot(dx, dy) < 6) return;
      if (!h.moved) { h.moved = true; h.it.classList.add('is-held'); h.it.style.zIndex = ++top; }
      h.it._x = h.x0 + Math.min(h.max[0], Math.max(h.min[0], dx));
      h.it._y = h.y0 + Math.min(h.max[1], Math.max(h.min[1], dy));
      h.it.style.translate = `${h.it._x}px ${h.it._y}px`;
    });
    const drop = () => {
      if (!held) return;
      const h = held; held = null;
      h.it.classList.remove('is-held');
      if (h.moved) { h.it._skip = true; setTimeout(() => { h.it._skip = false; }, 0); }
    };
    window.addEventListener('pointerup', drop);
    window.addEventListener('pointercancel', drop);
    fridge.addEventListener('click', (e) => { const it = e.target.closest('.mg'); if (it && it._skip) { e.preventDefault(); e.stopPropagation(); } }, true);
    // The first time the fridge comes into view, a few of them show what they can do
    if ('IntersectionObserver' in window && !calm()) {
      const eye = new IntersectionObserver((es) => {
        if (!es.some((e) => e.isIntersecting)) return;
        eye.disconnect();
        ['chicago', 'yellowstone', 'losangeles'].forEach((place, j) => {
          const it = fridge.querySelector(`[data-place="${place}"]`);
          if (it) setTimeout(() => { if (!it.classList.contains('is-open')) it._play(); }, 500 + j * 1100);
        });
      }, { threshold: 0.35 });
      eye.observe(fridge);
    }
    // A different width lays the doors out again, so everything goes back to its place
    let wide = innerWidth;
    window.addEventListener('resize', () => {
      if (innerWidth === wide) return;
      wide = innerWidth;
      fridge.querySelectorAll('.mg').forEach((it) => { it._x = it._y = 0; it.style.translate = ''; });
    });
  }

  // ─── Travels page ───
  const mapBox = document.getElementById('travelMap');
  const list = document.getElementById('trips');
  if (!mapBox || !list) return;

  const stats = document.getElementById('travelStats');
  if (stats) {
    const total = trips.reduce((s, t) => s + t.km, 0);
    stats.textContent = `${trips.length} ${trips.length === 1 ? 'trip' : 'trips'} · ${visited.length} places · ${km(total)} km`;
  }

  // Pages of a travel journal
  const RIDE = {   // small drawings for the ticket
    air: 'M18 3Q20.5 3 20.5 8V12L33 19V22L20.5 18.5V24L24 27V29L18 27.5L12 29V27L15.5 24V18.5L3 22V19L15.5 12V8Q15.5 3 18 3Z',
    rail: 'M8 4H28Q32 4 32 9V20Q32 24 28 24H8Q4 24 4 20V9Q4 4 8 4ZM8 9V15H16V9ZM20 9V15H28V9ZM10 24L6 29M26 24L30 29M9 19.5H12M24 19.5H27',
    road: 'M3 21V15L8 13L12 6H25L31 13L34 15V21H31A4 4 0 0 1 23 21H14A4 4 0 0 1 6 21ZM14 8.5L11.5 13H18V8.5ZM20.5 8.5V13H27L24 8.5Z',
    sea: 'M4 18H33L28 26H9ZM18 3V18M18 5L29 15H18ZM16 8L8 15H16Z',
  };
  const tape = (t, cls) => {
    const { MARKS, TAILS } = window.POSTMARKS, m = MARKS[`${t.place}@${t.from}`] || MARKS[t.place] || {};
    const svg = svgEl('svg', { class: `tv-tape ${cls}`, viewBox: '0 0 150 26', preserveAspectRatio: 'xMinYMid slice', 'aria-hidden': 'true', focusable: 'false' });
    svg.innerHTML = [0, 1, 2, 3].map((i) => `<g transform="translate(${i * 41 - 91} -26) scale(.64)">${TAILS[m.tail] || TAILS.road}</g>`).join('');
    return svg;
  };
  // The month, with my days circled
  const calendar = (t) => {
    const a = parse(t.from), b = parse(t.to) || a;
    if (!a || !a.m) return null;
    const last = new Date(a.y, a.m, 0).getDate(), lead = new Date(a.y, a.m - 1, 1).getDay();
    const end = b.y === a.y && b.m === a.m ? b.d : last;
    const box = el('div', 'tv-cal');
    box.setAttribute('aria-hidden', 'true');
    box.append(el('b', '', `${MONTHS[a.m - 1]} ${a.y}`));
    'SMTWTFS'.split('').forEach((d) => box.append(el('i', '', d)));
    for (let d = 1; d <= last; d++) {
      const c = el('span', a.d && d >= a.d && d <= end ? 'is-in' : '', String(d));
      if (d === 1) c.style.gridColumnStart = lead + 1;
      if (a.d && d === a.d) c.classList.add('is-first');
      if (a.d && d === end) c.classList.add('is-last');
      box.append(c);
    }
    return box;
  };

  trips.forEach((t) => {
    const li = inked(el('li', `tv-card tv-sheet-${t.no % 4}`), t);
    li.id = t.id;
    const paper = el('div', 'tv-paper');

    li.append(tape(t, 'is-top'));
    const top = el('p', 'tv-top');
    const modes = [...new Set(t.by)].filter(Boolean);
    top.append(el('span', 'tv-no', `No. ${String(t.no).padStart(3, '0')}`));
    paper.append(top);

    const head = el('div', 'tv-head'), names = el('div', 'tv-names'), cal = calendar(t);
    names.append(el('h2', 'tv-title', roughly(t) || placeName(t.main)));
    // The stops, joined by how I got from one to the next
    const stops = el('ol', 'tv-stops');
    t.keys.forEach((k, j) => {
      const s = el('li', '', PLACES[k].zh || PLACES[k].name);
      if (j) s.dataset.by = t.by[j - 1] || 'any';
      stops.append(s);
    });
    names.append(stops);
    head.append(names);
    if (cal) head.append(cal);
    paper.append(head);

    if (t.km || modes.length) {
      const stub = el('p', 'tv-ticket');
      modes.forEach((m) => {
        const i = svgEl('svg', { viewBox: '0 0 36 31', 'aria-hidden': 'true', focusable: 'false' });
        i.innerHTML = `<path d="${RIDE[m]}"/>`;
        stub.append(i);
      });
      stub.append(el('span', 'tv-by', modes.length ? `By ${modes.join(' & ')}` : 'On the way'), el('span', 'tv-when', t.km ? `${km(t.km)} km` : ''));
      paper.append(stub);
    }
    if (t.note) { const p = el('p', 'tv-say'); p.append(el('span', '', t.note)); paper.append(p); }

    if (t.log) {
      const log = el('ol', 'tv-log');
      log.tabIndex = 0;                                                // it scrolls
      t.log.forEach((g) => {
        const it = el('li');
        it.append(el('span', 'tv-log-at', [g.on, g.at].filter(Boolean).join(' · ')), g.say ? el('p', 'tv-log-say', g.say) : '');
        if (g.pics) {
          const row = el('div', 'tv-log-pics');
          row.dataset.credit = 'Photo: Annemi Li';
          g.pics.forEach((n, i) => {
            const video = /\.mp4$/i.test(n), name = n.replace(/\.mp4$/i, '');
            const fig = el('figure', video ? 'is-video' : ''), a = el('a'), img = el('img');
            fig.dataset.location = g.at || t.main.name;
            fig.dataset.year = t.from.slice(0, 4);
            a.href = `${t.shots}${name}.${video ? 'mp4' : 'jpg'}`;
            a.dataset.lightbox = 'travels';
            img.src = `${t.shots}${name}-sm.jpg`; img.loading = 'lazy'; img.decoding = 'async';
            img.alt = `${g.at || t.main.name}, ${video ? 'video' : 'photograph'} ${i + 1}`;
            a.append(img);
            fig.append(a);
            row.append(fig);
          });
          it.append(row);
        }
        log.append(it);
      });
      paper.append(log);
    }

    const stamps = el('div', 'tv-stamps');
    stamps.dataset.credit = 'Photo: Annemi Li';
    const photos = t.photos || [];
    photos.forEach((ph, i) => {
      const said = ph.cap && !t.quiet, look = said ? 'is-polaroid' : ['is-perf', 'is-taped', 'is-perf', 'is-corners'][i % 4];
      const fig = el('figure', `tv-stamp ${look}` + (ph.tall ? ' is-tall' : '') + (/\.mp4$/i.test(ph.lg || '') ? ' is-video' : ''));
      fig.dataset.location = ph.at || t.main.name;
      if (ph.by) fig.dataset.credit = `Photo: ${ph.by}`;
      const d = parse(t.from);
      if (d) fig.dataset.year = String(d.y);
      const a = el('a');
      a.href = ph.lg || ph.src;
      a.dataset.lightbox = 'travels';
      const img = el('img');
      img.src = ph.src; img.loading = 'lazy'; img.decoding = 'async';
      img.alt = ph.cap || `${t.main.name}, photograph ${i + 1}`;
      a.append(img);
      fig.append(a, el('figcaption', said ? 'tv-cap' : 'sr-only', ph.cap || placeName(t.main)));
      if (look === 'is-taped' || (said && i % 2)) fig.append(tape(t, 'is-small'));
      stamps.append(fig);
    });
    if (!photos.length) stamps.classList.add('is-bare');
    if (!photos.length && !t.log) li.classList.add('is-short');
    const mark = el('span', 'tv-mark');
    mark.append(postmark(t));
    stamps.append(mark);
    paper.append(stamps);

    const show = el('button', 'tv-show', 'Show on map');
    show.type = 'button';
    show.dataset.trip = t.id;
    show.setAttribute('aria-pressed', 'false');
    paper.append(show);

    li.append(paper);
    list.append(li);
  });

  // Map
  const svg = svgEl('svg', { class: 'tv-svg', role: 'group', 'aria-label': 'Map of the places I have travelled to, with the routes between them' });
  const globe = svgEl('path', { class: 'tv-globe' });
  const grat = svgEl('path', { class: 'tv-grat' });
  const land = svgEl('path', { class: 'tv-land', 'fill-rule': 'evenodd' });
  const coast = svgEl('path', { class: 'tv-coast' });
  const shore = [3, 2, 1].map((n) => svgEl('path', { class: `tv-shore is-${n}` }));   // tide lines, as on an old chart
  const gRoutes = svgEl('g', { class: 'tv-routes' });
  const gPins = svgEl('g', { class: 'tv-pins' });
  svg.append(globe, grat, ...shore, land, coast, gRoutes, gPins);
  mapBox.prepend(svg);
  // The map is stuck into the left-hand page: tape on two corners, folds, and a compass rose
  const rose = svgEl('svg', { class: 'tv-rose', viewBox: '-50 -56 100 106', 'aria-hidden': 'true', focusable: 'false' });
  rose.innerHTML = '<circle r="33" class="a"/><circle r="29.5" class="a" stroke-dasharray="1 3.6"/>' + [45, 135, 225, 315].map((d) => `<g transform="rotate(${d})"><path class="b" d="M0-27L5-5L0 0Z"/><path class="c" d="M0-27L-5-5L0 0Z"/></g>`).join('')
    + [0, 90, 180, 270].map((d) => `<g transform="rotate(${d})"><path class="b" d="M0-40L7-7L0 0Z"/><path class="c" d="M0-40L-7-7L0 0Z"/></g>`).join('') + '<text y="-43" text-anchor="middle">N</text>';
  const folds = el('span', 'tv-folds');
  folds.setAttribute('aria-hidden', 'true');
  mapBox.append(folds, rose);
  if (trips.length) mapBox.parentNode.append(tape(trips[0], 'is-map is-a'), tape(trips[trips.length - 1], 'is-map is-b'));

  // The outline of the world and a 30° grid.
  globe.setAttribute('d', toPath(alongEdge(-180, -90, 90).concat(alongEdge(180, 90, -90)), true));
  {
    let d = '';
    for (let lon = -150; lon < 180; lon += 30) d += toPath(alongEdge(wrap(lon - CENTER), -90, 90));
    for (let lat = -60; lat <= 60; lat += 30) d += toPath([[-180, lat], [180, lat]]);
    grat.setAttribute('d', d);
  }

  // Routes: one path per trip (all its legs).
  const routeOf = {};
  const boxOf = {};
  trips.forEach((t) => {
    const g = inked(svgEl('g', { class: 'tv-route' }), t);
    const box = { x0: Infinity, y0: Infinity, x1: -Infinity, y1: -Infinity };
    const grow = (p) => { box.x0 = Math.min(box.x0, p[0]); box.x1 = Math.max(box.x1, p[0]); box.y0 = Math.min(box.y0, p[1]); box.y1 = Math.max(box.y1, p[1]); };
    t.keys.forEach((k) => grow(xy(PLACES[k])));
    t.legs.forEach((leg, j) => {
      let d = '';
      cutLine(leg.pts).forEach((piece) => {
        d += toPath(piece);
        piece.forEach((q) => grow(project(q[0], q[1])));
      });
      g.append(svgEl('path', { d, 'data-by': t.by[j] }));
    });
    boxOf[t.id] = box;
    if (!t.legs.length) return;
    routeOf[t.id] = g;
    gRoutes.append(g);
  });

  // Pins: one per place.
  const pinOf = {};
  visited.forEach((k) => {
    const p = PLACES[k], at = xy(p);
    const g = svgEl('g', { class: 'tv-pin', tabindex: '0', role: 'button', 'aria-label': `${placeName(p)} — show trips` });
    g.dataset.place = k;
    g.dataset.x = at[0]; g.dataset.y = at[1];
    const label = svgEl('text', p.label === 'left' ? { x: -10, y: 4, class: 'tv-label', 'text-anchor': 'end' } : { x: 10, y: 4, class: 'tv-label' });
    label.textContent = p.zh ? `${p.zh} ${p.name}` : p.name;
    g.append(svgEl('circle', { r: 13, class: 'tv-hit' }), svgEl('circle', { r: 5.5, class: 'tv-dot' }), label);
    pinOf[k] = g;
    gPins.append(g);
  });

  // ─── View: pan, zoom, fly ───
  const view = { x: 0, y: 0, w: W, h: H };
  const MIN_W = 16, MAX_W = W * 1.04;
  let size = { w: 1, h: 1 }, raf = 0;
  const measure = () => {
    const r = mapBox.getBoundingClientRect();
    size = { w: Math.max(1, r.width), h: Math.max(1, r.height) };
  };
  function setView(v) {
    const a = size.w / size.h;
    const w = Math.min(MAX_W, Math.max(MIN_W, v.w)), h = w / a;
    // Stay on the map: no further than its edges, or centred when the frame is bigger than the world.
    const keep = (c, half, max) => (2 * half >= max ? max / 2 : Math.min(max - half, Math.max(half, c)));
    const cx = keep(v.x + v.w / 2, w / 2, W), cy = keep(v.y + v.h / 2, h / 2, H);
    view.x = cx - w / 2; view.y = cy - h / 2; view.w = w; view.h = h;
    svg.setAttribute('viewBox', `${f2(view.x)} ${f2(view.y)} ${f2(w)} ${f2(h)}`);
    const k = w / size.w;                                    // map units per screen pixel
    for (const key in pinOf) {
      const g = pinOf[key];
      g.setAttribute('transform', `translate(${g.dataset.x} ${g.dataset.y}) scale(${k.toFixed(4)})`);
    }
    svg.classList.toggle('is-far', w > 420);                 // too far out for every label
    placeLabels();
  }
  // Keep the names inside the frame and off each other: try the usual side, then the other,
  // then a little above or below; a name with no room left waits for a hover or a closer zoom.
  function placeLabels() {
    const k = view.w / size.w, H_ = 15, taken = [];
    const pins = Object.keys(pinOf).map((key) => ({ key, g: pinOf[key], on: pinOf[key].classList.contains('is-on') }))
      .sort((a, b) => b.on - a.on);
    const at = (g) => [(g.dataset.x - view.x) / k, (g.dataset.y - view.y) / k];
    const hits = (b, o) => b[0] < o[2] && b[2] > o[0] && b[1] < o[3] && b[3] > o[1];
    const dots = pins.map((p) => { const [x, y] = at(p.g); return { key: p.key, b: [x - 7, y - 7, x + 7, y + 7] }; });
    pins.forEach(({ key, g }) => {
      const label = g.querySelector('.tv-label'), lw = label.getComputedTextLength();
      if (!lw) return;
      const [x, y] = at(g), left = PLACES[key].label === 'left';
      const spots = [];
      [0, -11, 11, -20, 20].forEach((dy) => [left, !left].forEach((l) => spots.push([l, dy])));
      const fit = spots.find(([l, dy]) => {
        const x0 = l ? x - 10 - lw : x + 10, b = [x0, y + dy - H_ / 2, x0 + lw, y + dy + H_ / 2];
        if (b[0] < 6 || b[2] > size.w - 6) return false;
        if (taken.some((o) => hits(b, o)) || dots.some((d) => d.key !== key && hits(b, d.b))) return false;
        taken.push(b);
        return true;
      });
      g.classList.toggle('is-crowded', !fit);
      const [l, dy] = fit || [x > size.w / 2, 0];
      label.setAttribute('x', l ? -10 : 10);
      label.setAttribute('y', 4 + dy);
      label.setAttribute('text-anchor', l ? 'end' : 'start');
    });
  }
  function frame(box, pad) {
    const a = size.w / size.h;
    let w = Math.max(box.x1 - box.x0, 1) * (1 + 2 * pad), h = Math.max(box.y1 - box.y0, 1) * (1 + 2 * pad);
    w = Math.max(w, 20); h = Math.max(h, 20 / a);
    if (w / h < a) w = h * a; else h = w / a;
    return { x: (box.x0 + box.x1) / 2 - w / 2, y: (box.y0 + box.y1) / 2 - h / 2, w, h };
  }
  function fly(to) {
    cancelAnimationFrame(raf);
    if (calm()) { setView(to); return; }
    const from = { x: view.x, y: view.y, w: view.w, h: view.h }, t0 = performance.now(), dur = 620;
    const step = (now) => {
      const u = Math.min(1, (now - t0) / dur), e = u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;
      setView({ x: from.x + (to.x - from.x) * e, y: from.y + (to.y - from.y) * e, w: from.w + (to.w - from.w) * e, h: from.h + (to.h - from.h) * e });
      if (u < 1) raf = requestAnimationFrame(step);
    };
    raf = requestAnimationFrame(step);
  }
  const allBox = () => {
    const b = { x0: Infinity, y0: Infinity, x1: -Infinity, y1: -Infinity };
    trips.forEach((t) => { const o = boxOf[t.id]; b.x0 = Math.min(b.x0, o.x0); b.y0 = Math.min(b.y0, o.y0); b.x1 = Math.max(b.x1, o.x1); b.y1 = Math.max(b.y1, o.y1); });
    return isFinite(b.x0) ? b : { x0: 0, y0: 0, x1: W, y1: H };
  };
  const home = () => frame(allBox(), 0.14);
  const world = () => frame({ x0: 0, y0: 0, x1: W, y1: H }, 0);
  function zoom(factor, cx, cy) {
    const w = Math.min(MAX_W, Math.max(MIN_W, view.w * factor)), f = w / view.w;
    if (cx == null) { cx = view.x + view.w / 2; cy = view.y + view.h / 2; }
    cancelAnimationFrame(raf);
    setView({ x: cx - (cx - view.x) * f, y: cy - (cy - view.y) * f, w, h: view.h * f });
  }

  // ─── Selection: a trip or a place ───
  const readout = document.getElementById('travelReadout');
  let current = null;                                        // { trip } | { place } | null
  function paint() {
    const trip = current && current.trip ? byId(current.trip) : null;
    const place = current && current.place ? current.place : null;
    svg.classList.toggle('has-on', !!(trip || place));
    trips.forEach((t) => {
      const on = trip ? t === trip : place ? t.keys.includes(place) : false;
      if (routeOf[t.id]) routeOf[t.id].classList.toggle('is-on', on);
      const card = document.getElementById(t.id);
      card.classList.toggle('is-on', on);
      card.querySelector('.tv-show').setAttribute('aria-pressed', String(!!trip && t === trip));
    });
    for (const k in pinOf) pinOf[k].classList.toggle('is-on', trip ? trip.keys.includes(k) : k === place);
    placeLabels();
    if (!readout) return;
    readout.textContent = '';
    if (trip) {
      readout.append(el('span', 'tv-read-head', `No. ${String(trip.no).padStart(3, '0')} · ${placeName(trip.main)}`));
      readout.append(el('span', 'tv-read-sub', [trip.keys.map((k) => PLACES[k].name).join(' → '), when(trip), trip.km ? `${km(trip.km)} km` : ''].filter(Boolean).join(' · ')));
    } else if (place) {
      const there = trips.filter((t) => t.keys.includes(place));
      readout.append(el('span', 'tv-read-head', placeName(PLACES[place])));
      const row = el('span', 'tv-read-sub');
      there.forEach((t) => {
        const b = el('button', 'tv-jump', `No. ${String(t.no).padStart(3, '0')} · ${when(t)}`);
        b.type = 'button'; b.dataset.jump = t.id;
        row.append(b);
      });
      if (!there.length) row.append('Been there. No date yet');
      readout.append(row);
    } else {
      readout.append(el('span', 'tv-read-sub', 'Pick a place on the map, or a page'));
    }
  }
  function select(next, opts) {
    current = next;
    paint();
    if (opts && opts.still) return;
    if (next && next.trip) fly(frame(boxOf[next.trip], 0.22));
    else if (next && next.place) { const at = xy(PLACES[next.place]); fly(frame({ x0: at[0] - 13, x1: at[0] + 13, y0: at[1] - 9, y1: at[1] + 9 }, 0)); }
    else fly(home());
  }
  const scrollTo = (node) => node.scrollIntoView({ behavior: calm() ? 'auto' : 'smooth', block: 'center' });

  list.addEventListener('click', (e) => {
    const b = e.target.closest('.tv-show');
    if (!b) return;
    const same = current && current.trip === b.dataset.trip;
    select(same ? null : { trip: b.dataset.trip });
    if (!same) {
      const r = mapBox.getBoundingClientRect();
      if (r.top < 60 || r.bottom > window.innerHeight) scrollTo(mapBox);
    }
  });
  const pickPin = (g) => {
    const k = g.dataset.place;
    select(current && current.place === k ? null : { place: k });
  };
  let dragged = false;
  gPins.addEventListener('click', (e) => {
    const g = e.target.closest('.tv-pin');
    if (g && !dragged) pickPin(g);
  });
  gPins.addEventListener('keydown', (e) => {
    const g = e.target.closest('.tv-pin');
    if (g && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); pickPin(g); }
  });
  if (readout) readout.addEventListener('click', (e) => {
    const b = e.target.closest('[data-jump]');
    if (!b) return;
    const card = document.getElementById(b.dataset.jump);
    scrollTo(card);
    card.querySelector('.tv-show').focus({ preventScroll: true });
  });
  mapBox.querySelectorAll('[data-map]').forEach((b) => b.addEventListener('click', () => {
    const what = b.dataset.map;
    if (what === 'in') zoom(0.6);
    else if (what === 'out') zoom(1 / 0.6);
    else if (what === 'world') { select(null, { still: true }); fly(world()); }
    else select(null);
  }));

  // Mouse: drag to pan. Trackpad pinch (or ctrl + wheel): zoom at the pointer. Touch scrolls the page as usual.
  let drag = null;
  svg.addEventListener('pointerdown', (e) => {
    dragged = false;
    if (e.pointerType === 'touch' || e.button !== 0) return;
    drag = { id: e.pointerId, x: e.clientX, y: e.clientY, vx: view.x, vy: view.y, moved: false };
  });
  svg.addEventListener('pointermove', (e) => {
    if (!drag || e.pointerId !== drag.id) return;
    const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
    if (!drag.moved && Math.hypot(dx, dy) < 4) return;
    if (!drag.moved) { drag.moved = true; svg.setPointerCapture(drag.id); svg.classList.add('is-dragging'); cancelAnimationFrame(raf); }
    const k = view.w / size.w;
    setView({ x: drag.vx - dx * k, y: drag.vy - dy * k, w: view.w, h: view.h });
  });
  const drop = (e) => {
    if (!drag || e.pointerId !== drag.id) return;
    dragged = drag.moved;
    drag = null;
    svg.classList.remove('is-dragging');
  };
  svg.addEventListener('pointerup', drop);
  svg.addEventListener('pointercancel', drop);
  svg.addEventListener('wheel', (e) => {
    if (!e.ctrlKey && !e.metaKey) return;
    e.preventDefault();
    const r = svg.getBoundingClientRect();
    zoom(Math.exp(e.deltaY * 0.01), view.x + ((e.clientX - r.left) / r.width) * view.w, view.y + ((e.clientY - r.top) / r.height) * view.h);
  }, { passive: false });

  // First frame, and keep the frame when the box changes shape.
  measure();
  setView(home());
  paint();
  if ('ResizeObserver' in window) {
    new ResizeObserver(() => {
      const c = { x: view.x + view.w / 2, y: view.y + view.h / 2 }, w = view.w;
      measure();
      setView({ x: c.x - w / 2, y: c.y - (w * size.h / size.w) / 2, w, h: w * size.h / size.w });
    }).observe(mapBox);
  }
  // travels.html#trip-… opens on that trip.
  const openHash = () => {
    const at = decodeURIComponent(location.hash.slice(1)), t = byId(at);
    if (t) select({ trip: t.id });
    else if (at.startsWith('at-') && pinOf[at.slice(3)]) { select({ place: at.slice(3) }); mapBox.scrollIntoView({ block: 'center' }); }
  };
  openHash();
  window.addEventListener('hashchange', openHash);

  // ─── Coastlines ───
  const note = document.getElementById('travelMapNote');
  fetch(LAND_URL)
    .then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then((topo) => {
      const tf = topo.transform;
      const arcs = topo.arcs.map((arc) => {
        if (!tf) return arc;
        let x = 0, y = 0;
        return arc.map((p) => { x += p[0]; y += p[1]; return [x * tf.scale[0] + tf.translate[0], y * tf.scale[1] + tf.translate[1]]; });
      });
      const ringOf = (idx) => {
        let pts = [];
        idx.forEach((i) => {
          const a = i < 0 ? arcs[~i].slice().reverse() : arcs[i];
          pts = pts.concat(pts.length ? a.slice(1) : a);
        });
        return pts;
      };
      let fill = '';
      const walk = (g) => {
        if (g.type === 'GeometryCollection') g.geometries.forEach(walk);
        else if (g.type === 'Polygon') g.arcs.forEach((r) => cutRing(ringOf(r)).forEach((pc) => { fill += toPath(pc, true); }));
        else if (g.type === 'MultiPolygon') g.arcs.forEach((poly) => poly.forEach((r) => cutRing(ringOf(r)).forEach((pc) => { fill += toPath(pc, true); })));
      };
      Object.keys(topo.objects).forEach((k) => walk(topo.objects[k]));
      land.setAttribute('d', fill);

      // The coast is the same arcs as lines — minus the data's own seam down 180° and along the pole.
      const SEAM = wrap(180 - CENTER);
      const seam = (p) => Math.abs(p[0] - SEAM) < 0.02 || p[1] < -89.9;
      let line = '';
      arcs.forEach((arc) => cutLine(arc).forEach((piece) => {
        let run = [];
        for (let i = 0; i < piece.length; i++) {
          if (i && seam(piece[i]) && seam(piece[i - 1])) {
            if (run.length > 1) line += toPath(run);
            run = [];
          }
          run.push(piece[i]);
        }
        if (run.length > 1) line += toPath(run);
      }));
      coast.setAttribute('d', line);
      shore.forEach((p) => p.setAttribute('d', line));
      mapBox.classList.add('has-land');
    })
    .catch(() => {
      if (note) note.textContent = 'The coastlines did not load — the routes are still true.';
    });
})();
