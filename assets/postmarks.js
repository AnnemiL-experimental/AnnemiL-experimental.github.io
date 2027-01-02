/* ANNEMI — Travels: the postmarks
   One pictorial postmark for every trip, drawn in a single ink like the ones a
   post office keeps for its own sights. travels.js adds the name and the date.
     edge   the outline (see EDGES)      tail   the cancel lines beside it (see TAILS)
     art    the picture, on a 140 × 140 field; round marks keep it inside a circle of 47 about the middle
   The key is the place, or place + '@' + the day it began when I went more than once. */
(function () {
  'use strict';
  const K = (d) => `<path class="k" d="${d}"/>`, P = (d) => `<path class="p" d="${d}"/>`;
  const L = (d, w = 2) => `<path class="l" stroke-width="${w}" d="${d}"/>`, W = (d, w = 2) => `<path class="w" stroke-width="${w}" d="${d}"/>`;
  const C = (x, y, r) => `<circle class="k" cx="${x}" cy="${y}" r="${r}"/>`, D = (x, y, r) => `<circle class="p" cx="${x}" cy="${y}" r="${r}"/>`;
  const O = (x, y, r, w = 2) => `<circle class="l" stroke-width="${w}" cx="${x}" cy="${y}" r="${r}"/>`;
  const G = (t, s) => `<g transform="${t}">${s}</g>`;
  const N = (n, f) => Array.from({ length: n }, (_, i) => f(i)).join('');
  const f1 = (n) => n.toFixed(1);
  const at = (r, a, x = 70, y = 70) => `${f1(x + r * Math.cos(a))} ${f1(y + r * Math.sin(a))}`;
  const T = Math.PI * 2;
  const star = (x, y, r) => K('M' + N(10, (i) => (i ? 'L' : '') + at(i % 2 ? r * .42 : r, i * T / 10 - T / 4, x, y)) + 'Z');

  // ─── Outlines ───
  const ring = (n, a, b, soft) => 'M' + N(n, (i) => soft
    ? `${i ? '' : at(a, 0)}Q${at(b, (i + .5) * T / n)} ${at(a, (i + 1) * T / n)}`
    : `${i ? 'L' : ''}${at(a, i * T / n)}L${at(b, (i + .5) * T / n)}`) + 'Z';
  const EDGES = {
    round:   { rim: 1, d: 'M70 4A66 66 0 1 1 69.9 4Z' },
    petal:   { rim: 1, d: ring(20, 64, 72, true) },
    teeth:   { rim: 1, d: ring(40, 63, 69) },
    sun:     { rim: 1, d: ring(24, 62, 70) },
    gate:    { band: 100, d: 'M8 136V62Q8 4 70 4T132 62V136Z' },
    card:    { band: 100, d: 'M14 8H126Q134 8 134 16V128Q134 136 126 136H14Q6 136 6 128V16Q6 8 14 8Z' },
    wall:    { band: 100, d: 'M5 136V20H15V8H31V20H43V8H59V20H81V8H97V20H109V8H125V20H135V136Z' },
    house:   { band: 100, d: 'M8 136V50L70 3L132 50V136Z' },
    door:    { band: 100, d: 'M12 136V40H6V30H20Q30 5 70 5T120 30H134V40H128V136Z' },
    eight:   { band: 86, d: 'M43 4H97L136 43V97L97 136H43L4 97V43Z' },
    six:     { band: 86, d: 'M70 2L131 36V104L70 138L9 104V36Z' },
    oval:    { band: 86, d: 'M70 2C104 2 126 32 126 70S104 138 70 138S14 108 14 70S36 2 70 2Z' },
    peach:   { band: 84, d: 'M74 15C56 4 6 10 6 70C6 112 46 136 70 136C96 136 134 112 134 70C134 10 90 4 74 15Z', out: K('M74 13Q80-6 106-4Q100 14 74 13Z') + W('M79 10Q90 2 100 0', 1.4) + L('M74 15Q72 8 66 3', 3) },
  };

  // ─── Cancel lines ───
  const five = (f) => N(5, (i) => f(44 + i * 13));
  const TAILS = {
    sea:    five((y) => L(`M143 ${y}q8-7 16 0t16 0 16 0 14 0`)),
    hill:   five((y) => L(`M143 ${y + 3}l9-9 7 6 11-10 9 9 8-6 9 8 9-6`)),
    wall:   five((y) => L(`M143 ${y + 3}h8v-6h8v6h8v-6h8v6h8v-6h8v6h8v-6h6`)),
    rail:   N(2, (i) => L(`M143 ${54 + i * 26}h62M143 ${62 + i * 26}h62`) + L(N(9, (k) => `M${147 + k * 7} ${50 + i * 26}v16`), 2.4)),
    bamboo: five((y) => L(`M143 ${y}h17m4 0h20m4 0h17M162 ${y - 3}v6m24-6v6`)),
    road:   L('M143 44h62M143 96h62', 2.6) + L('M143 70h12m6 0h12m6 0h12m6 0h8', 3),
    steam:  N(5, (i) => L(`M${150 + i * 12} 98q-8-9 0-18t0-18 0-18`)),
    roof:   five((y) => L(`M143 ${y - 3}` + 'q5 7 10 0'.repeat(6))),
  };

  // ─── Things that come up more than once ───
  const palm = (x, y, h, s = 1, lean = 0) => L(`M${x} ${y}q${lean * .2} ${-h * .5} ${lean} ${-h}`, 2.8 * s) + G(`translate(${x + lean} ${y - h}) scale(${s})`,
    K('M0 0Q-9-9-19-2Q-10-3 0 0ZM0 0Q9-9 19-2Q10-3 0 0ZM0 0Q-13-1-16 10Q-9 3 0 0ZM0 0Q13-1 16 10Q9 3 0 0ZM0 0Q-7-13-14-13Q-5-9 0 0ZM0 0Q7-13 14-13Q5-9 0 0ZM0 0Q-5 5-4 13Q1 6 0 0Z'));
  const waves = (y, n = 3, x = 14, w = 112) => N(n, (i) => L(`M${x} ${y + i * 6}` + 'q4-4 8 0t8 0'.repeat(Math.ceil(w / 16)), 1.6));
  const eaves = (x, y, w, h) => K(`M${x - w} ${y}Q${x - w * .62} ${y - h * .22} ${x - w * .4} ${y - h}H${x + w * .4}Q${x + w * .62} ${y - h * .22} ${x + w} ${y}Q${x + w * .9} ${y + 1} ${x + w * .82} ${y + 3}H${x - w * .82}Q${x - w * .9} ${y + 1} ${x - w} ${y}Z`)
    + W(N(7, (i) => `M${f1(x + (i - 3) * w * .11)} ${y - h + 2}L${f1(x + (i - 3) * w * .2)} ${y - 1}`), 1);
  const pane = (x, y, c, r, w = 3, h = 4, gx = 6, gy = 8) => P(N(r, (j) => N(c, (i) => `M${x + i * gx} ${y + j * gy}h${w}v${h}h-${w}Z`)));

  const MARKS = {
    // The city wall, and a leaf from the plane trees
    nanjing: { edge: 'gate', tail: 'wall', art:
      eaves(70, 42, 34, 12) + K('M46 44H94V56H46Z') + pane(51, 47, 6, 1, 4, 6, 7) + K('M8 56H18V62H26V56H36V62H44V56H54V62H62V56H72V62H80V56H90V62H98V56H108V62H116V56H126V62H132V100H8Z')
      + P('M57 100V84Q57 71 70 71T83 84V100ZM24 100V89Q24 80 32 80T40 89V100ZM100 100V89Q100 80 108 80T116 89V100Z') + W('M10 70H50M90 70H130M12 77H22M42 77H54M86 77H98M118 77H130', 1)
      + G('translate(33 36) rotate(-24)', K('M0 12Q-3 6-12 8Q-9 3-15-2Q-9-2-9-9Q-4-5 0-15Q4-5 9-9Q9-2 15-2Q9 3 12 8Q3 6 0 12Z') + L('M0 10V21', 1.8) + W('M0 10V-8M0 6L-8-3M0 6L8-3', 1)) },

    // The tower, the moon, and petals
    tokyo: { edge: 'petal', tail: 'sea', art:
      D(92, 48, 13) + O(92, 48, 13, 2) + K('M70 24L72 40L75 58Q79 82 90 106H81Q79 94 70 94T59 106H50Q61 82 65 58L68 40Z') + P('M69 62H71L73 70H67ZM66 75H74L76 84H64Z') + K('M62 56H78V60H62ZM57 73H83V78H57Z') + W('M66 41L74 48M74 41L66 48', 1)
      + K('M24 106V94H31V90H39V97H46V106ZM94 106V92H101V97H108V88H112V106Z') + L('M24 106H116', 2.4)
      + [[42, 44, 0], [108, 72, 30], [36, 70, 60], [54, 32, 15]].map(([x, y, a]) => G(`translate(${x} ${y}) rotate(${a}) scale(.8)`, N(5, (i) => G(`rotate(${i * 72})`, K('M0 0Q-5-5-2-9L0-7L2-9Q5-5 0 0Z'))) + D(0, 0, 1.2))).join('') },

    // The train that goes through the block of flats
    'chongqing@2019-07-04': { edge: 'card', tail: 'rail', art:
      K('M50 8H128V54H50ZM50 76H128V100H50Z') + P(N(3, (j) => N(6, (i) => `M${57 + i * 12} ${16 + j * 12}h7v7h-7Z`)) + N(6, (i) => `M${57 + i * 12} ${84}h7v7h-7Z`)) + P('M50 54H128V76H50Z') + L('M50 54H128M50 76H128', 1.6)
      + K('M8 71H134V75H8Z') + K('M14 57Q14 54 18 54H100V70H12Q9 70 10 66Z') + P('M15 58H25V64H13ZM31 58H40V64H31ZM45 58H54V64H45ZM59 58H68V64H59ZM73 58H82V64H73ZM87 58H95V64H87Z') + K('M24 75H32V100H24Z') + L('M8 92Q16 84 24 92M32 90Q40 84 50 92', 1.6) + L('M12 34q5-6 11-2q8-4 13 3h-26M30 22q4-5 9-2', 1.6) },

    // The nine-grid pot
    'chongqing@2020-12-23': { edge: 'eight', tail: 'steam', art:
      K('M20 52A50 34 0 0 1 120 52A50 34 0 0 1 20 52Z') + P('M26 52A44 28 0 0 1 114 52A44 28 0 0 1 26 52Z') + K('M29 52A41 25 0 0 1 111 52A41 25 0 0 1 29 52Z') + W('M55 28V76M85 28V76M31 43H109M31 61H109', 3.4)
      + [[43, 52, 10], [70, 35, 80], [97, 54, 140], [66, 70, 30]].map(([x, y, a]) => G(`translate(${x} ${y}) rotate(${a})`, P('M-8 2Q-2-5 8-3Q0 5-8 2Z') + W('M7-3l4-2', 1.4))).join('') + D(70, 52, 5) + O(70, 52, 2.4, 1.6) + D(98, 36, 2.4) + D(92, 69, 2.6) + D(44, 36, 2.4) + D(43, 67, 2.4) + D(79, 47, 1.6) + D(62, 56, 1.6)
      + L('M12 50H20M120 50H130', 5) + L('M50 14q-5-4 0-8M70 13q-5-4 0-8M90 14q-5-4 0-8', 1.8) },

    // The snow mountain, and the cloud that will not get off it
    lijiang: { edge: 'round', tail: 'hill', art:
      K('M18 92L34 66L42 71L58 42L65 50L74 30L84 47L90 42L104 66L110 62L124 92Z') + P('M58 42L65 50L74 30L84 47L90 42L97 54L90 53L86 62L79 52L74 64L67 55L60 66L55 56L49 60Z') + W('M42 71L37 84M104 66L108 82M63 74L58 88M84 72L90 88', 1.2)
      + P('M14 86Q20 76 31 79Q36 69 48 74Q56 66 66 73Q77 64 87 74Q98 69 104 79Q117 76 126 86V122H14Z') + L('M20 86Q24 79 32 81Q37 72 47 77M52 78Q58 69 67 76Q77 68 86 77M92 79Q99 73 104 82Q113 78 121 86', 1.8) + L('M28 95H58M66 95H114M38 102H82M90 102H104M50 109H92', 1.6) + L('M30 42q5-4 9 0q4-4 9 0M98 34q5-5 10 0', 1.6) },

    // The Great Wall, walking into the sea
    qinhuangdao: { edge: 'wall', tail: 'sea', art:
      O(108, 40, 10, 2) + K('M5 60L34 54V46H38V50H43V46H48V50H53V46H58V50H62V46H67V56L90 64V60H94V64H98V60H102V64H106V84H5Z') + P('M46 60Q50 54 54 60V68H46Z') + W('M6 68L34 62M67 63L104 72M10 76H40M60 76H104M20 72V76M30 65V69M76 68V76M90 71V76', 1)
      + waves(80, 1, 104, 26) + P('M5 86Q20 80 36 86T70 86 104 86 136 86V100H5Z') + waves(87, 3, 6, 128) + L('M76 34q5-5 9 0q4-5 9 0M62 28q4-4 7 0q3-4 7 0', 1.8) },

    // The towers across the river, and a ferry
    'shanghai@2019-08-03': { edge: 'round', tail: 'sea', art:
      L('M56 22V36', 2) + C(56, 40, 5) + K('M54 44H58V56H54Z') + C(56, 63, 10) + K('M50 70L45 92H49L54 72ZM62 70L67 92H63L58 72ZM54 72H58V92H54Z') + C(56, 82, 4) + W('M47 61H65M47 65H65', 1)
      + K('M78 92V48Q79 34 86 28Q90 42 92 60V92ZM96 92V44L102 36L108 44V92ZM30 92V70H40V92Z') + P('M99 41H105L103.5 47H100.5Z') + W('M82 40Q88 60 84 90M88 38Q86 64 90 90', 1) + pane(33, 74, 2, 2, 2, 4, 4, 8)
      + L('M23 92H117', 2.4) + K('M50 103H88L84 109H54ZM58 98H78V103H58Z') + waves(99, 1, 26, 20) + waves(106, 1, 88, 16) },

    // A stone-framed door down a lane
    'shanghai@2020-09-03': { edge: 'door', tail: 'wall', art:
      K('M36 38H104V44H100V100H92V46H48V100H40V44H36Z') + K('M40 36Q46 14 70 14T100 36Z') + P('M46 34Q52 20 70 20T94 34Z') + G('translate(70 30)', K('M0-8Q5-5 3-1Q9-3 9 3H-9Q-9-3-3-1Q-5-5 0-8Z')) + K('M52 50H69V100H52ZM71 50H88V100H71Z') + W('M55 54H66V72H55ZM55 77H66V96H55ZM74 54H85V72H74ZM74 77H85V96H74Z', 1.2) + `<circle class="w" stroke-width="1.6" cx="65" cy="76" r="2.6"/><circle class="w" stroke-width="1.6" cx="75" cy="76" r="2.6"/>`
      + L(N(6, (i) => `M12 ${52 + i * 8}H36M104 ${52 + i * 8}H128`) + N(6, (i) => `M${i % 2 ? 20 : 28} ${52 + i * 8}v8M${i % 2 ? 112 : 120} ${52 + i * 8}v8`), 1.1) + L('M12 48L36 44M104 44L128 48', 1.6) },

    // Citrus groves under the San Gabriel mountains
    azusa: { edge: 'sun', tail: 'hill', art:
      D(70, 70, 47) + C(93, 42, 8) + K('M22 70L36 52L44 58L58 40L68 52L76 46L92 62L102 56L118 72V80H22Z') + P('M58 40L64 47L60 52L57 48L52 56L50 50ZM36 52L40 55L37 60L33 58Z') + [[34, 91, 5], [45, 88, 4], [87, 87, 3.4], [96, 86, 3.4], [106, 88, 4]].map(([x, y, q]) => C(x, y, q) + L(`M${x} ${y}v${q + 3}`, 1.6)).join('')
      + C(66, 94, 16) + D(66, 94, 13) + N(8, (i) => G(`translate(66 94) rotate(${i * 45})`, K('M0-2Q-5-9-3-11.5Q0-13 3-11.5Q5-9 0-2Z'))) + K('M90 97Q92 88 101 90Q100 98 90 97Z') + C(91, 104, 7) + D(89, 101, 1.4) },

    // A bowl of trotter soup on Wangping Street
    'chengdu@2021-03-10': { edge: 'round', tail: 'steam', art:
      P('M28 64Q70 40 112 64Z') + K('M24 66Q28 104 56 108H84Q112 104 116 66Q70 84 24 66Z') + L('M24 65Q28 50 70 50T116 65Q112 79 70 79T24 65Z', 2.4) + K('M38 66Q36 56 50 55Q62 48 76 52Q92 52 98 60Q106 66 96 70Q80 76 62 73Q44 73 38 66Z') + W('M46 63Q56 57 68 58M74 66Q82 62 92 65', 1.6)
      + D(33, 65, 2.4) + D(107, 66, 2.4) + O(48, 74, 2, 1.2) + O(88, 75, 2, 1.2) + W('M32 84Q70 104 108 84', 1.8) + W('M44 95q5-4 10 0t10 1 10 0 10-1 10 0', 1.4) + L('M112 88L128 34M118 88L134 38', 2.4) + L('M50 42q-6-6 0-12t0-10M70 38q-6-6 0-12t0-10M90 42q-6-6 0-12t0-10', 2.2) },

    // Tea with a lid, at the teahouse in the park
    'chengdu@2023-06-13': { edge: 'oval', tail: 'steam', art:
      K('M44 40Q50 28 64 27V23H76V27Q90 28 96 40Z') + W('M52 37Q58 31 66 30', 1.4) + P('M40 42H100Q98 66 82 72H58Q42 66 40 42Z') + L('M40 43H100Q98 66 82 73H58Q42 66 40 43Z', 2.4) + K('M34 74Q70 88 106 74Q100 82 70 82T34 74Z')
      + G('translate(70 57)', K('M0-9Q4-5 0 0Q-4-5 0-9ZM0 0Q9-6 11 0Q6 5 0 0ZM0 0Q-9-6-11 0Q-6 5 0 0ZM0 0Q5 5 3 10Q-3 8 0 0Z')) + L('M49 52Q53 48 52 58M91 52Q87 48 88 58', 1.4) + L('M58 20q-5-4 0-8M70 17q-5-4 0-8M82 20q-5-4 0-8', 1.8) },

    // The bar on Linjiang West Road: the surfboard over the door, the brazier, a camp chair
    'chengdu@2023-12-26': { edge: 'card', tail: 'steam', art:
      K('M22 26Q70 8 118 26Q70 46 22 26Z') + W('M30 21Q70 14 110 21M30 32Q70 39 110 32', 1.4) + G('translate(14 3.5) scale(.8)', W('M70 19V22M62 25V22.5H78V25M64 27H76M71 27Q67 30 63 31M69 29.5Q73 32 71 35.5L68 34.5M76 28L72 30.5L77 34', 1.5)) + L('M34 38V96M46 40V96M90 40V96M102 38V96', 2) + K('M46 44H90V96H46Z') + P('M58 52H78V72H58Z') + L('M62 57H74M62 62H74M62 67H74', 2)
      + N(6, (i) => K(`M37 ${44 + i * 8}h5v4h-5Z`) + K(`M93 ${46 + i * 8}h5v4h-5Z`)) + P('M52 70H72L71 84H53Z') + L('M53 71H71L70 83H54Z', 1.8) + W('M54 84L72 98M70 84L52 98M49 80H55M69 80H75', 2.2) + K('M106 98L103 84H127L124 98Z') + K('M105 82Q103 70 111 62Q112 68 114 68Q114 58 120 54Q119 62 124 68Q129 74 125 82Z') + P('M111 82Q110 76 114 72Q116 74 117 70Q121 76 119 82Z') },

    // Fried noodles, as good as ever
    chengdu: { edge: 'card', tail: 'steam', art:
      K('M26 52L34 28Q66 20 98 28L106 52Z') + P('M38 48L42 34Q66 28 90 34L94 48Z') + K('M18 54H114L104 94H28Z') + L('M28 52q6-12 14-3t14-2 14 1 14-1 14 3', 3) + L('M32 45q8-8 16-1t16-3 16 3 14-2', 2) + W('M26 64H106M29 74H103M31 84H101', 1.4) + L('M62 44L122 16M66 50L126 23', 3) },

    // Asleep at Haneda again
    'tokyo@2023-04-18': { edge: 'round', tail: 'road', art:
      L('M22 34H118M44 24V74M96 24V74', 1.6) + G('translate(70 46) rotate(-12)', K('M-26 0Q-24-6-14-6H16Q26-5 28 0Q24 4 14 4H-18Q-25 4-26 0ZM-23-3L-28-15H-21L-13-5ZM-2 0L-12 12H-4L10 1Z') + W('M-12-2H18', 1.4)) + K('M24 88H116V94H24Z') + L('M34 94V108M70 94V108M106 94V108', 3) + C(39, 80, 6.5) + K('M46 87Q48 74 62 74H92Q104 76 114 84V87Z') + W('M64 76Q68 82 66 86M84 76Q88 82 86 86', 1.4) + L('M46 66h6l-6 6h6M56 58h5l-5 5h5', 1.6) },

    // The copper pot
    beijing: { edge: 'gate', tail: 'steam', art:
      K('M62 24H78L84 60H56Z') + L('M66 20q-5-5 0-9M74 20q-5-5 0-9', 2) + K('M22 58H118Q116 84 86 86H54Q24 84 22 58Z') + P('M30 62H110Q108 66 100 67H40Q32 66 30 62Z') + K('M58 58H82V68H58Z') + C(44, 64, 2.4) + C(52, 65, 2) + C(92, 64, 2.4) + C(100, 63, 2) + O(18, 66, 5, 3) + O(122, 66, 5, 3) + K('M50 86H90L94 97H46Z') + P('M54 89H60V95H54ZM64 89H70V95H64ZM74 89H80V95H74Z') + W('M34 74Q70 82 106 74', 1.6) },

    // Chased the sunset, and caught it
    weizhou: { edge: 'sun', tail: 'sea', art:
      C(70, 56, 15) + W('M52 60H88M54 65H86', 1.8) + L('M24 40H46M94 36H116M34 48H50M92 47H108', 1.8) + K('M22 70H118V73H22Z') + K('M28 70L31 64H48L45 70ZM36 64V57H41V64ZM92 70L95 63H112L109 70ZM98 63V54H103V63Z') + waves(79, 3, 22, 98) + K('M22 100Q36 90 50 98Q60 92 72 100T118 98V122H22Z') },

    // The boat and its red light, leaving the pier
    madison: { edge: 'house', tail: 'sea', art:
      K('M54 46Q55 32 69 29V22H71V29Q85 32 86 46H92V52H48V46Z') + L('M14 54H126', 2) + N(9, (i) => C(18 + i * 13, 51, 1.3)) + K('M38 72H100L92 84H50Z') + K('M58 72V62H78L82 72Z') + W('M44 77H95', 1.5) + L('M70 62V50', 2) + C(42, 67, 3) + L('M35 62l3 2M33 68h4M42 59v3', 1.6) + waves(88, 2, 12, 116) },

    // Mango, pomelo and sago after midnight
    'losangeles@2025-12-13': { edge: 'eight', tail: 'steam', art:
      K('M30 54H110Q108 84 84 86H56Q32 84 30 54Z') + P('M36 57H104Q100 63 86 64H54Q40 63 36 57Z') + K('M46 58l7-2 2 5-7 2ZM62 57l7-1 1 5-7 1ZM80 57l7 1-1 5-7-1ZM92 57l5 1-1 4-5-1Z') + C(58, 61, 1.4) + C(75, 59, 1.4) + C(90, 62, 1.4) + W('M40 72Q70 80 100 72', 1.6) + L('M84 52L112 22', 4) + star(34, 34, 4) + star(52, 24, 3) + star(74, 32, 3.4) },

    // The tower with a waist, and kapok
    guangzhou: { edge: 'oval', tail: 'sea', art:
      L(N(9, (i) => { const u = (i - 4) / 4; return `M${f1(70 + u * 14)} 26Q${f1(70 + u * 1.5 + 3)} 54 ${f1(70 + u * 20)} 86`; }) + N(9, (i) => { const u = (i - 4) / 4; return `M${f1(70 + u * 14)} 26Q${f1(70 - u * 9)} 54 ${f1(70 + u * 20)} 86`; }), 1.3) + L('M56 26Q64 54 50 86M84 26Q76 54 90 86', 2.4) + L('M56 26H84M60 38H80M63 50H77M62 62H78M57 74H83', 1.6) + L('M70 26V6', 2.4)
      + L('M18 62Q34 60 44 44M100 78Q108 60 122 56', 2.4) + [[44, 40], [27, 56], [106, 60]].map(([x, y]) => G(`translate(${x} ${y})`, N(5, (i) => G(`rotate(${i * 72})`, K('M0 0Q-7-5-4-12Q0-14 4-12Q7-5 0 0Z'))) + D(0, 0, 3) + C(0, 0, 1.4))).join('') + C(33, 60, 2.8) + C(116, 57, 2.8) },

    // Shells and boats
    beihai: { edge: 'petal', tail: 'sea', art:
      C(48, 42, 8) + K('M72 62Q68 40 84 28Q94 44 92 62ZM68 62Q56 58 54 48Q64 46 69 54Z') + W('M74 52Q82 48 92 51M76 42Q83 39 89 41', 1.2) + K('M52 66H102L95 75H60Z') + waves(80, 1, 26, 88) + D(66, 98, 18)
      + K('M66 112L46 98Q46 84 56 84Q60 78 66 80Q72 78 76 84Q86 84 86 98Z') + W('M66 110L52 90M66 110L59 85M66 110V83M66 110L73 85M66 110L80 90', 1.4) + K('M60 108H72V114H60Z') + star(98, 98, 8) + L('M28 90q4-4 8 0t8 0', 1.6) },

    // The Bean, with the city bent in it
    'chicago@2022-09-04': { edge: 'round', tail: 'hill', art:
      K('M28 66V48H36V40H42V66ZM45 66V30H49V22H51V30H54V22H56V30H60V66ZM63 66V44H72V66ZM75 66V36L81 28L87 36V66ZM90 66V26H93V20H95V26H99V66ZM102 66V46H110V66Z') + pane(47, 34, 2, 4, 3, 4, 6, 8) + pane(78, 40, 2, 3, 2.5, 4, 5, 8) + P('M20 90Q18 62 44 60Q58 58 70 59Q100 56 116 74Q126 96 104 99Q92 100 84 92Q70 82 56 92Q46 101 32 99Q20 98 20 90Z')
      + K('M24 88Q22 66 46 64Q70 62 94 64Q114 70 115 84Q114 95 102 95Q94 94 86 87Q70 76 54 87Q46 96 34 95Q25 94 24 88Z') + W('M30 84Q32 72 48 70M54 70H58M100 72Q108 76 109 84', 2.2) + P('M62 74V69H65V66H67V74ZM69 74V65H71V74ZM73 74V68H77V74ZM79 74V67H81V74Z') + L('M30 104H110', 2) + C(64, 98, 1.8) + L('M64 100V104', 2.4) + C(76, 98, 1.8) + L('M76 100V104', 2.4) },

    // The elevated train, round a corner in March
    'chicago@2025-03-08': { edge: 'card', tail: 'rail', art:
      K('M10 60V30H26V60ZM30 60V18H44V60ZM96 60V22H110V60ZM114 60V34H130V60Z') + pane(13, 34, 2, 3, 4, 4, 6, 8) + pane(33, 23, 2, 4, 3, 4, 5, 8) + pane(99, 27, 2, 4, 3, 4, 5, 8) + pane(117, 38, 2, 3, 4, 4, 6, 8)
      + P('M46 66V32Q46 26 52 26H88Q94 26 94 32V66Z') + K('M48 66V34Q48 28 54 28H86Q92 28 92 34V66Z') + P('M53 37H64V52H53ZM67 37H73V60H67ZM76 37H87V52H76ZM58 31H82V34H58Z') + D(55, 59, 2.4) + D(85, 59, 2.4) + K('M6 66H134V72H6Z') + W('M8 69H132', 1) + K('M28 72H34V100H28ZM106 72H112V100H106Z') + L('M34 74L50 88M28 74L14 88M106 74L90 88M112 74L126 88', 2) + L('M14 88H126', 2.4) + C(60, 22, 1.2) + C(76, 18, 1.2) + C(90, 16, 1.2) + C(20, 22, 1.2) + C(54, 14, 1.2) + C(120, 20, 1.2) },

    // The observatory, and the hills full of lights
    losangeles: { edge: 'sun', tail: 'road', art:
      D(70, 70, 47) + star(44, 38, 4) + star(98, 34, 3) + star(60, 28, 2.4) + K('M56 58A14 14 0 0 1 84 58Z') + W('M70 45V57', 2) + K('M54 58H86V74H54Z') + K('M36 62A6 6 0 0 1 48 62V74H36ZM92 62A6 6 0 0 1 104 62V74H92Z') + K('M46 66H94V74H46Z') + P('M58 63H61V72H58ZM64 63H67V72H64ZM73 63H76V72H73ZM79 63H82V72H79Z')
      + K('M22 88Q34 74 56 74H90Q108 76 118 88V118H22Z') + P(N(34, (i) => { const x = 28 + (i * 37) % 86, y = 84 + (i * 17) % 28; return `M${x} ${y}h2.4v2.4h-2.4Z`; })) + palm(30, 86, 30, .75, -2) + palm(110, 86, 36, .8, 2) },

    // The eight-sided hall in the old palace
    shenyang: { edge: 'eight', tail: 'roof', art:
      C(70, 10, 3.4) + K('M68 13H72V18H68Z') + K('M32 38Q56 34 64 17H76Q84 34 108 38L104 42H36Z') + W('M64 22Q56 34 44 39M68 20Q64 32 58 40M72 20Q76 32 82 40M76 22Q84 34 96 39', 1.1) + K('M44 42H96V48H44Z') + K('M20 62Q40 57 46 48H94Q100 57 120 62L116 66H24Z') + W('M50 50Q44 58 34 63M58 50Q54 58 50 64M66 50L64 64M74 50L76 64M82 50Q86 58 90 64M90 50Q96 58 106 63', 1.1)
      + K('M30 66H36V84H30ZM46 66H52V84H46ZM88 66H94V84H88ZM104 66H110V84H104Z') + K('M55 68H85V84H55Z') + pane(58, 71, 4, 1, 4, 10, 7) + K('M22 82H118V86H22Z') + L('M48 84Q42 78 48 74T46 66M92 84Q98 78 92 74T94 66', 2) + L('M16 34q5-5 10-1q5-3 9 2h-22M106 26q5-5 10-1q4-2 8 2h-20', 1.6) },

    // The Needle, among glass flowers
    'seattle@2023-10': { edge: 'round', tail: 'sea', art:
      L('M70 22V34', 2) + K('M62 38Q70 31 78 38L90 43Q92 46 86 47H54Q48 46 50 43ZM58 47H82L78 51H62Z') + W('M54 44H86', 1) + K('M65 51H75L72 72Q74 94 81 110H75L70 92L65 110H59Q66 94 68 72Z')
      + [[42, 80, 13], [98, 74, 15], [34, 58, 8]].map(([x, y, r], j) => G(`translate(${x} ${y})`, N(9, (i) => G(`rotate(${i * 40 + j * 12})`, L(`M0 0Q${r * .5} ${-r * .5} 0 ${-r}Q${-r * .4} ${-r * 1.2} ${-r * .4} ${-r * .8}`, 2))) + C(0, 0, r * .28) + L(`M0 ${r * .3}Q3 ${f1((110 - y) * .5)} 0 ${110 - y}`, 2.2))).join('') + L('M26 110H114', 2) + L('M42 52l-4 7M96 50l-4 7M108 54l-4 7M50 62l-3 6M88 60l-3 6', 1.4) },

    // The station clock, the mountain, and the train south along the coast
    'seattle@2025-07-18': { edge: 'card', tail: 'rail', art:
      K('M44 62L74 28L82 34L90 26L128 62Z') + P('M74 28L82 34L90 26L100 36L94 42L90 37L84 45L78 38L70 46L64 40Z') + P('M16 72V26H36V72Z') + K('M18 72V28H22L26 12L30 28H34V72Z') + D(26, 37, 5.5) + O(26, 37, 5.5, 1.2) + L('M26 37V33.5M26 37H29', 1.2) + pane(21, 47, 2, 3, 3, 5, 6.5, 8)
      + K('M34 66H112Q124 66 128 80H34Z') + P('M40 69H50V74H40ZM54 69H64V74H54ZM68 69H78V74H68ZM82 69H92V74H82ZM108 69H114Q118 70 120 74H108Z') + W('M36 77H126', 1) + C(46, 82, 3) + C(56, 82, 3) + C(74, 82, 3) + C(84, 82, 3) + C(104, 82, 3) + C(114, 82, 3) + L('M6 86H134', 2.4) + waves(92, 2, 8, 124) + L('M108 18q4-5 8 0q4-5 8 0M94 14q3-3 6 0q3-3 6 0', 1.6) },

    // A geodesic globe, a flamingo, and fireworks
    orlando: { edge: 'teeth', tail: 'sea', art:
      C(62, 62, 27) + W([-18, -9, 0, 9, 18].map((o) => { const h = Math.sqrt(26 * 26 - o * o); return `M${f1(62 - h)} ${62 + o}H${f1(62 + h)}`; }).join('') + [-2, -1, 0, 1, 2].map((k) => [1, -1].map((s) => { const o = k * 9, h = Math.sqrt(26 * 26 - o * o), a = Math.PI / 3 * s, c = Math.cos(a), n = Math.sin(a); return `M${f1(62 - n * o - c * h)} ${f1(62 + c * o - n * h)}L${f1(62 - n * o + c * h)} ${f1(62 + c * o + n * h)}`; }).join('')).join(''), 1.2) + K('M44 84L36 104H40L49 87ZM80 84L88 104H84L75 87Z')
      + G('translate(-6 0)', L('M94 98V110M101 98L99 104L102 110', 1.8) + K('M86 92Q88 82 100 84Q110 86 114 94Q100 102 90 98Q86 96 86 92Z') + L('M90 91Q80 82 90 76T92 62Q88 56 83 60', 3.4) + K('M85 57L78 62L80 68L84 64Z'))
      + [[102, 46, 10], [36, 36, 7]].map(([x, y, r]) => L(N(10, (i) => `M${at(r * .4, i * T / 10, x, y)}L${at(r, i * T / 10, x, y)}`), 1.8)).join('') + L('M26 105H78', 2) + waves(110, 1, 44, 50) },

    // The Gothic tower and the elms
    newhaven: { edge: 'gate', tail: 'wall', art:
      K('M58 100V44H60V34H63V26H66V18L70 9L74 18V26H77V34H80V44H82V100Z') + K('M56 44L58 32L60 44ZM80 44L82 32L84 44ZM61 34L62.5 24L64 34ZM76 34L77.5 24L79 34Z') + P('M63 64V50Q66 44 69 50V64ZM71 64V50Q74 44 77 50V64ZM64 90V72Q70 64 76 72V90ZM67.5 40V34Q70 30 72.5 34V40Z') + O(70, 82, 4, 1.4)
      + K('M10 100V80H16V76H20V80H26V76H30V80H36V76H40V80H46V76H50V80H58V100ZM82 100V80H90V76H94V80H100V76H104V80H110V76H114V80H120V76H124V80H130V100Z') + P('M18 96V89Q21 84 24 89V96ZM32 96V89Q35 84 38 89V96ZM46 96V89Q49 84 52 89V96ZM88 96V89Q91 84 94 89V96ZM102 96V89Q105 84 108 89V96ZM116 96V89Q119 84 122 89V96Z')
      + [[32, 56], [108, 54]].map(([x, y]) => L(`M${x} 78V${y}M${x} ${y + 12}L${x - 9} ${y}M${x} ${y + 10}L${x + 9} ${y - 2}`, 2.6) + C(x - 9, y - 2, 7) + C(x + 9, y - 3, 7) + C(x, y - 9, 9) + D(x - 3, y - 9, 1.4) + D(x + 6, y - 4, 1.4) + D(x - 9, y, 1.4)).join('') },

    // A lobster
    'boston@2024-11-27': { edge: 'round', tail: 'sea', art:
      G('translate(70 71) scale(.84) rotate(14) translate(-70 -67)', K('M70 44Q82 50 80 68Q78 74 70 74T60 68Q58 50 70 44Z') + N(5, (i) => K(`M${61 + i * .8} ${76 + i * 6}Q70 ${72 + i * 6} ${79 - i * .8} ${76 + i * 6}L${78 - i * .8} ${80 + i * 6}Q70 ${83 + i * 6} ${62 + i * .8} ${80 + i * 6}Z`)) + K('M70 104Q60 106 58 116Q66 116 70 110Q74 116 82 116Q80 106 70 104Z') + W('M70 52V68M64 58Q66 64 64 70M76 58Q74 64 76 70', 1.2)
        + L('M62 56Q46 56 44 46M78 56Q94 56 96 46', 4) + K('M44 48Q30 44 34 26Q38 22 42 30L45 36Q46 24 52 26Q58 40 48 48ZM96 48Q110 44 106 26Q102 22 98 30L95 36Q94 24 88 26Q82 40 92 48Z') + L('M60 62Q46 64 40 74M60 67Q48 72 44 84M62 72Q54 80 52 92M80 62Q94 64 100 74M80 67Q92 72 96 84M78 72Q86 80 88 92', 2) + L('M67 45Q62 34 66 24M73 45Q78 34 74 24', 1.6)) },

    // The bookshop's shelves out in the lot
    'boston@2025-04': { edge: 'card', tail: 'wall', art:
      L(N(4, (i) => `M6 ${14 + i * 7}H134`) + N(4, (j) => N(8, (i) => `M${12 + i * 17 + (j % 2) * 8} ${14 + j * 7 - (j ? 0 : 0)}v7`)), 1) + P('M34 14H106V34H34Z') + G('translate(70 24) rotate(-4)', K('M-34-5H22L34 0L22 5H-34Z') + W('M-26-5V5M20-5V5M-24 0H18', 1.3))
      + N(2, (j) => K(`M10 ${64 + j * 29}H130V${68 + j * 29}H10Z`) + N(19, (i) => { const h = 15 + (i * 7 + j * 5) % 8, x = 13 + i * 6.1, y = 64 + j * 29; return i === 11 - j * 5 ? '' : (i * 3 + j) % 4 ? K(`M${f1(x)} ${y - h}h5v${h}h-5Z`) + W(`M${f1(x + 1)} ${y - h + 4}h3M${f1(x + 1)} ${y - 5}h3`, 1) : L(`M${f1(x + .6)} ${y - h + .6}h3.8v${h}h-3.8Z`, 1.2); })) + K('M8 40H12V98H8ZM128 40H132V98H128Z') },

    // A peach, and the road into the fog
    atlanta: { edge: 'peach', tail: 'road', art:
      K('M58 84L67 48H73L82 84Z') + W('M70 50V54M70 58V64M70 69V80', 2) + K('M6 70Q30 60 64 56L56 84H10Z') + K('M134 70Q110 60 76 56L84 84H130Z') + W('M14 74Q36 66 60 63M18 80Q38 74 58 71M126 74Q104 66 80 63M122 80Q102 74 82 71', 1.1)
      + [[28, 60, 1.1], [44, 56, .8], [54, 53, .5], [114, 60, 1.1], [97, 56, .8], [86, 53, .5]].map(([x, y, s]) => G(`translate(${x} ${y}) scale(${s})`, K('M0-26L8-12H4L10-3H-10L-4-12H-8Z') + L('M0-4V3', 2.4))).join('') + L('M24 40H50M72 40H92M100 40H118M28 46H40M48 46H78M88 46H112M34 34H56M80 34H106', 1.6) + L('M74 15Q64 24 65 34', 2) },

    // The house with stairs that go nowhere
    sanjose: { edge: 'house', tail: 'roof', art:
      K('M54 100V44L70 24L86 44V100Z') + K('M66 24V14H67L70 7L73 14H74V24Z') + K('M20 100V62L38 46L54 62V100ZM86 100V66L103 50L120 66V100Z') + W(N(4, (i) => `M22 ${66 + i * 3}H53`) + N(4, (i) => `M88 ${70 + i * 3}H119`), .8) + P('M64 54Q70 46 76 54V64H64ZM30 68H36V80H30ZM40 68H46V80H40ZM95 72H101V84H95ZM105 72H111V84H105Z') + W('M70 48V64', 1) + P('M62 74H78V90H62Z') + K('M64 76H71V90H64Z') + D(69, 83, .9)
      + P('M78 90H82V92H78Z') + L('M103 50V42M38 46V38', 1.8) + C(103, 41, 1.8) + C(38, 37, 1.8) + W('M24 100V88H30V92H36V96H42V100', 1.6) + P('M90 90H98V100H90ZM102 90H110V100H102Z') + L('M8 99H132', 2) + L('M48 28q4-4 7 0q3-4 7 0', 1.4) },

    // Looking for The Starry Night
    newyork: { edge: 'round', tail: 'wall', art:
      L('M46 46a4 4 0 1 1 5 4a8 8 0 1 1 6-9a13 13 0 1 1-24 8M58 52Q70 60 80 52a5 5 0 1 0-6-6a9 9 0 0 1 16-2a13 13 0 0 1-12 16M26 66Q40 72 56 64M88 62Q100 66 114 60M30 40Q34 30 44 28M62 34Q74 26 84 30', 2) + C(100, 40, 5) + O(100, 40, 9, 1.6) + star(66, 28, 2.4) + star(110, 54, 2.4)
      + P('M22 118V84H40V74H54V62H70V84H84V72H104V88H118V118Z') + K('M20 118V88H30V80H38V118ZM40 118V72H44V66H52V72H55V118ZM58 118V66Q58 60 60 58L62.5 44L65 58Q67 60 67 66V118ZM70 118V86H80V118ZM82 118V76L89 70L96 76V118ZM98 118V84H108V118ZM110 118V92H120V118Z') + W('M59 66Q62.5 58 66 66M60 71Q62.5 65 65 71', 1.2) + pane(43, 78, 2, 5, 3, 4, 6, 8) + pane(60, 78, 1, 5, 5, 3, 6, 8) + pane(85, 82, 2, 4, 3, 4, 5, 8) + pane(22, 92, 2, 3, 4, 3, 7, 8) + pane(73, 90, 1, 3, 4, 4, 6, 8) + pane(101, 88, 1, 3, 4, 4, 6, 8)
      + K('M71 86V80H79V86ZM70 80L75 75L80 80Z') },

    // A gorge, and the footbridge over it
    ithaca: { edge: 'oval', tail: 'hill', art:
      K('M14 30H40Q48 38 42 48Q50 58 44 68Q50 76 46 86H14ZM126 30H100Q92 38 98 48Q90 58 96 68Q90 76 94 86H126Z') + W('M16 40H38M18 50H40M16 60H43M20 70H42M16 78H46M102 40H124M100 50H122M97 60H124M98 70H120M94 78H124', 1.3)
      + K('M34 24H106V28H34Z') + L('M36 24V17M46 24V17M56 24V17M66 24V17M76 24V17M86 24V17M96 24V17M104 24V17M34 17H106', 1.3) + L('M36 28Q70 44 104 28', 2) + L('M56 40V52Q54 60 56 66V84M62 38V54Q60 62 62 70V84M68 39V50Q70 60 68 84M74 38V52Q72 62 75 70V84M80 40V54Q83 64 80 84M50 52V66M87 50V68', 1.8) + D(56, 80, 5) + D(70, 82, 6) + D(84, 80, 5) + L('M46 82q5-7 11-1q6-7 13 0q6-7 13 0q6-5 11 1', 1.8)
      + [[22, 28], [32, 24], [118, 28], [109, 24]].map(([x, y]) => G(`translate(${x} ${y}) scale(.7)`, K('M0-24L8-10H4L10 0H-10L-4-10H-8Z'))).join('') },

    // Old Faithful, and someone who has seen it before
    yellowstone: { edge: 'six', tail: 'hill', art:
      K('M10 62L30 46L42 54L56 42L70 54L88 40L104 52L114 46L130 60V72H10Z') + P('M80 72Q82 40 78 26Q84 8 92 10Q104 8 104 24Q108 34 102 44L98 72Z') + L('M84 72Q87 44 83 30M95 72Q95 44 99 30M90 72V28', 1.8) + L('M80 34Q72 32 74 24Q72 14 82 14Q86 5 95 9Q105 7 106 17Q113 22 107 30Q106 36 99 35', 2.2) + K('M10 70H130V86H10Z') + W('M74 74H106M80 78H100', 1.4)
      + P('M16 84V60Q24 38 44 44Q66 46 70 58L72 84Z') + K('M20 66Q18 52 30 48Q38 38 50 46Q66 48 68 60Q69 68 66 70L67 84H62L60 73Q52 75 47 73L46 84H41L39 74Q34 76 30 74Q22 76 20 66Z') + K('M28 70Q30 80 25 82Q23 78 24 72Z') + W('M34 48Q44 56 38 70M26 60Q30 60 31 57', 1.3) + D(26.5, 63, 1.2) + L('M24 55Q17 55 18 47', 2) + L('M68 58Q73 64 71 70', 1.6) },

    // A turtle on the black sand, the volcano behind
    kona: { edge: 'teeth', tail: 'sea', art:
      K('M23 74Q44 66 56 44L62 42L67 45L73 42Q88 64 117 74V80H23Z') + W('M64 45Q62 54 66 60T64 74M69 45Q74 56 72 66', 1.8) + L('M62 38q-7-4-2-9q-5-7 4-8q3-6 9-1q8-2 7 5q6 5-2 9q-3 5-8 2', 1.8) + palm(104, 78, 26, .7, 4) + waves(82, 1, 24, 92) + K('M23 86H117V118H23Z')
      + G('translate(66 98) rotate(-14)', P('M-22 0Q-20-15 0-16T24 0Q20 13 0 14T-22 0Z') + P('M22-4Q34-10 37-2Q36 6 23 4Z') + P('M14-12Q20-26 30-24Q26-14 20-9ZM14 11Q18 22 28 22Q25 13 20 8ZM-16-9Q-24-18-30-14Q-26-7-20-5ZM-16 8Q-22 17-28 14Q-26 6-20 4Z') + K('M-18 0Q-16-12 0-12.5T20 0Q16 10 0 10.5T-18 0Z') + W('M-7-6L1-8L9-5L10 2L2 6L-6 4ZM-7-6L-13-8M1-8V-12M9-5L14-8M10 2L16 4M2 6V10M-6 4L-12 6', 1.4) + C(31, -3, 1.3)) },
  };

  window.POSTMARKS = { MARKS, EDGES, TAILS };
})();
