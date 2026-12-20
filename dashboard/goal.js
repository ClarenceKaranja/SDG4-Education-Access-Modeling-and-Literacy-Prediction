/* SDG 4 dashboard. Every figure shown comes from data.js, which src/build.py writes. */
(function () {
  "use strict";
  const { el, lineChart, bars, placeList, at, guess, SHAPES, dates } = window.SDGKit;
  const D = window.SDG_DATA, H = D.head;
  const $ = (id) => document.getElementById(id);
  const pct = (v) => `${v.toFixed(1)}%`;

  guess({ shape: SHAPES.person[0], size: SHAPES.person[1], columns: 10, truth: H.class_can_read, near: 1,
    reveal: [`It is about ${H.class_can_read} of 30.`, `The others could not read a short text, or were not in school.`] });

  /* Girls and boys */
  const place = $("place");
  placeList(place, D, (id, c) => (c.s.girls || []).length && (c.s.boys || []).length);
  let chart;
  function draw() {
    const p = D.regions[place.value] || D.countries[place.value], g = p.s.girls[p.s.girls.length - 1], b = at(p.s.boys, g[0]);
    $("says").textContent = `${p.name} in ${g[0]}: the completion rate was ${pct(g[1])} for girls` + (b === null ? "." : ` and ${pct(b)} for boys.`);
    const view = { series: [{ name: "Girls", colour: "var(--c1)", values: p.s.girls, dots: place.value in D.countries }, { name: "Boys", colour: "var(--c2)", values: p.s.boys, dots: place.value in D.countries }], format: pct, tick: (t) => `${t}%`,
      from: 1970, to: H.last, rest: g[0], max: Math.max(100, ...p.s.girls.map((v) => v[1]), ...p.s.boys.map((v) => v[1])), height: 330, label: `${p.name}: primary completion rate for girls and boys since 1970.` };
    if (chart) chart.update(view); else chart = lineChart($("lines"), view);
  }
  place.value = "SSF"; place.addEventListener("change", draw); draw();

  bars($("lowest"), { max: 100, rows: D.lowest.map(([, n, year, v]) => ({ name: `${n}, ${year}`, values: [{ value: v, text: pct(v), colour: "var(--c1)" }] })) });

  /* Reading at age ten */
  const region = $("region"), order = ["SSF", "MEA", "SAS", "EAS", "LCN", "ECS", "NAC"].filter((r) => D.reading.some(([id]) => D.countries[id].region === r));
  for (const r of order) region.append(el("option", { value: r }, D.regions[r].name));
  const reading = () => bars($("reading"), { max: 100, rows: D.reading.filter(([id]) => D.countries[id].region === region.value).sort((a, b) => b[3] - a[3])
    .map(([id, n, year, v]) => ({ name: `${n}, ${year}`, strong: id === "KEN", values: [{ value: v, text: String(Math.round(v)), colour: "var(--c4)" }] })) });
  region.addEventListener("change", reading); reading();

  bars($("test"), { rows: [["Following the trend", H.miss_trend, "var(--c4)"], ["Saying \"no change\"", H.miss_same, "var(--c3)"]].map(([name, v, colour]) => ({ name, values: [{ value: v, text: `missed by ${v.toFixed(1)} points`, colour }] })) });

  $("dates").textContent = dates(D.sources);
})();
