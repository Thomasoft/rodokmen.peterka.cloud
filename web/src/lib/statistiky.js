// Výpočty pro stránku Statistiky – svatby, děti, jména, vzdálenosti, povolání, domy, vojáci, gramotnost.
// Bere jen přímé předky (people) a jejich rodiny (families) ze site.json; vstup dostává parametrem,
// aby šel modul spustit i mimo Astro (node). Všechno stojí na textu faktů z data/osoby.py:
// „* 2. 3. 1930 Dříteň“, „× 11. 10. 1825 Černívsko, Anna …“, „† …“, „vojna: …“, „gramotnost: podpis|křížky – …“.
import { residences, placeCoords } from './mista.js';

const DATE = /(\d{1,2})\.\s*(\d{1,2})\.\s*(\d{4})/;
/** Datum z textu: { y, m, d, approx } – plné datum, nebo jen rok (approx, když je u něj „asi“, „≈“, „(?)“). */
const MESICE = ['lednu', 'únoru', 'březnu', 'dubnu', 'květnu', 'červnu', 'červenci', 'srpnu', 'září', 'říjnu', 'listopadu', 'prosinci'];
const MES = new RegExp(`\\b(${MESICE.join('|')})\\s+(\\d{4})`);
export function parseDate(t) {
  if (!t) return null;
  // platí první údaj v textu: plné datum, „v lednu 1805“, nebo jen rok (dál bývají data jiných událostí)
  const full = t.match(DATE), mon = t.match(MES), yr = t.match(/\b(1[5-9]\d\d|20\d\d)\b/);
  const pick = [full, mon, yr].filter(Boolean).sort((a, b) => a.index - b.index)[0];
  if (!pick) return null;
  if (pick === full) return { y: +full[3], m: +full[2], d: +full[1], approx: false };
  if (pick === mon && (!yr || mon.index <= yr.index)) return { y: +mon[2], m: MESICE.indexOf(mon[1]) + 1, d: null, approx: false };
  return { y: +yr[1], m: null, d: null, approx: /asi|≈|kolem|\(\?\)|před|po\s/.test(t.slice(0, yr.index + 4)) };
}
const months = (a, b) => (b.y - a.y) * 12 + (b.m - a.m) + ((b.d ?? 15) - (a.d ?? 15)) / 30;
const ageAt = (born, at) => (born.m && at.m ? Math.floor(months(born, at) / 12) : at.y - born.y);
const first = (p) => p.name.split(/\s+/)[0];
export const avg = (xs) => (xs.length ? Math.round((xs.reduce((s, x) => s + x, 0) / xs.length) * 10) / 10 : null);
export const median = (xs) => { const s = [...xs].sort((a, b) => a - b); return s.length ? (s.length % 2 ? s[(s.length - 1) / 2] : (s[s.length / 2 - 1] + s[s.length / 2]) / 2) : null; };

const birthOf = (p) => parseDate(p.facts.find((f) => f.startsWith('*')));
const marriagesOf = (p) => p.facts.filter((f) => f.startsWith('×')).map((f) => ({ f, d: parseDate(f) })).filter((x) => x.d);
const stem = (name) => (name.split(/\s+/).pop() || '').replace(/(ová|á|a)$/, '').slice(0, 5);

/** Sňatek rodiny (manžel × manželka): fakt z family.marriage, jinak ×, kde je zmíněné příjmení partnera. */
function familyMarriage(fam, people) {
  const f = people[fam.father], m = people[fam.mother];
  if (!f || !m) return null;
  const txt = fam.marriage?.[0] || marriagesOf(f).find((x) => x.f.includes(stem(m.name)))?.f || marriagesOf(m).find((x) => x.f.includes(stem(f.name)))?.f;
  const d = parseDate(txt);
  return d ? { d, text: txt } : null;
}

// ---- svatby ----
export function svatby(people, families) {
  const P = Object.values(people).filter((p) => p.k > 1 && p.st !== 'unk');
  // měsíce: každý sňatek jednou (podle data), i druhé sňatky
  const seen = new Map();
  for (const p of P) for (const x of marriagesOf(p)) if (x.d.m) seen.set(`${x.d.d}.${x.d.m}.${x.d.y}`, x.d);
  const mesice = Array.from({ length: 12 }, (_, i) => [...seen.values()].filter((d) => d.m === i + 1).length);
  // věk při prvním sňatku (nejstarší × osoby; když je to vdovec/vdova, už to první sňatek není)
  const vek = { M: [], F: [] };
  for (const p of P) {
    const b = birthOf(p);
    const ms = marriagesOf(p).sort((a, c) => a.d.y - c.d.y || (a.d.m ?? 0) - (c.d.m ?? 0));
    if (!b || !ms.length || /vdov/.test(ms[0].f)) continue;
    const age = ageAt(b, ms[0].d);
    if (age >= 12 && age <= 80) vek[p.sex === 'F' ? 'F' : 'M'].push({ p, age, y: ms[0].d.y });
  }
  // věkový rozdíl manželů v přímé linii
  const rozdil = [];
  for (const fam of Object.values(families)) {
    const f = people[fam.father], m = people[fam.mother];
    if (!f || !m || f.st === 'unk' || m.st === 'unk') continue;
    const bf = birthOf(f), bm = birthOf(m);
    if (!bf || !bm) continue;
    const diff = bf.m && bm.m ? Math.round(months(bf, bm) / 12) : bm.y - bf.y;   // + = muž je starší
    rozdil.push({ fam, f, m, diff });
  }
  // kdo se ženil / vdával víckrát
  const vicekrat = P.map((p) => ({ p, n: marriagesOf(p).length + (marriagesOf(p).length === 1 && /vdov/.test(marriagesOf(p)[0].f) ? 1 : 0) })).filter((x) => x.n > 1);
  return { pocet: seen.size, mesice, vek, rozdil, vicekrat };
}

// ---- děti: narození vůči svatbě rodičů, počty známých dětí, děti zemřelé v dětství ----
export function deti(people, families) {
  const vsvatbe = [];
  for (const fam of Object.values(families)) {
    const mar = familyMarriage(fam, people);
    const c = people[fam.child];
    const b = c && birthOf(c);
    if (!mar?.d.m || !b?.m) continue;
    vsvatbe.push({ fam, child: c, m: Math.round(months(mar.d, b) * 10) / 10 });
  }
  const skupiny = [
    ['narozené před svatbou', (x) => x.m < 0],
    ['narozené do 8 měsíců po svatbě', (x) => x.m >= 0 && x.m < 8],
    ['narozené 8–12 měsíců po svatbě', (x) => x.m >= 8 && x.m <= 12],
    ['narozené později', (x) => x.m > 12],
  ].map(([t, fn]) => ({ t, xs: vsvatbe.filter(fn) }));
  // známé děti rodiny = přímý předek (+ případně druhý přímý předek) + sourozenci (family.side, sib: ano)
  const rodiny = Object.values(families).filter((f) => people[f.father] || people[f.mother]).map((fam) => {
    const sib = (fam.side || []).filter((x) => x.sib === 'ano');
    const mladi = sib.filter((x) => {
      const yy = x.name.match(/(\d{4})\s*–\s*(\d{4})/);
      if (yy && +yy[2] - +yy[1] <= 5) return true;
      return /hned po narození|po porodu|jako kojen|psotník|(ve?|po)\s+(\d+|jednom|dvou|třech|čtyřech|pěti|šesti|sedmi|osmi|devíti|deseti|jedenácti)\s+(dn|týdn|měsíc)/i.test(x.text);
    });
    return { fam, n: (fam.children?.length || 1) + sib.length, sib: sib.length, mladi: mladi.length };
  });
  return { vsvatbe, skupiny, rodiny };
}

// ---- jména ----
export function jmena(people, families) {
  const P = Object.values(people).filter((p) => p.k > 1 && p.st !== 'unk' && !/…|\?/.test(first(p)));
  const top = (sex) => {
    const c = new Map();
    for (const p of P.filter((p) => (p.sex === 'F') === (sex === 'F'))) c.set(first(p), [...(c.get(first(p)) || []), p]);
    return [...c.entries()].map(([n, ps]) => ({ n, ps })).sort((a, b) => b.ps.length - a.ps.length || a.n.localeCompare(b.n, 'cs'));
  };
  // jméno po rodiči: syn jako otec, dcera jako matka (přímá linie)
  let poOtci = 0, synu = 0, poMatce = 0, dcer = 0;
  const priklady = [];
  for (const fam of Object.values(families)) {
    const c = people[fam.child];
    if (!c || c.st === 'unk' || /…|\?/.test(first(c))) continue;
    const par = people[c.sex === 'F' ? fam.mother : fam.father];
    if (!par || par.st === 'unk' || /…|\?/.test(first(par))) continue;
    const same = first(par) === first(c);
    if (c.sex === 'F') { dcer++; poMatce += same; } else { synu++; poOtci += same; }
    if (same) priklady.push({ par, c });
  }
  return { muzi: top('M'), zeny: top('F'), poOtci, synu, poMatce, dcer, priklady };
}

// ---- jak daleko si brali nevěstu: rodiště (jinak první bydliště) manžela a manželky ----
const km = (a, b) => {
  const R = 6371, r = (x) => (x * Math.PI) / 180;
  const h = Math.sin(r(b.lat - a.lat) / 2) ** 2 + Math.cos(r(a.lat)) * Math.cos(r(b.lat)) * Math.sin(r(b.lon - a.lon) / 2) ** 2;
  return 2 * R * Math.asin(Math.sqrt(h));
};
const home = (p) => {
  // rodiště jen z první části údaje o narození – za čárkou nebo v závorce bývá fara, rejstřík nebo bydliště rodičů
  const b = p.facts.find((f) => f.startsWith('*'))?.split(/[(,;]/)[0];
  const r = (b && residences({ facts: [b] })[0]) || residences(p)[0];
  const c = r && placeCoords(r.name);
  return c ? { name: r.name, ...c } : null;
};
export function vzdalenosti(people, families) {
  const out = [];
  for (const fam of Object.values(families)) {
    const f = people[fam.father], m = people[fam.mother];
    if (!f || !m || f.st === 'unk' || m.st === 'unk') continue;
    const a = home(f), b = home(m);
    if (a && b) out.push({ fam, f, m, a, b, km: Math.round(km(a, b) * 10) / 10 });
  }
  return out.sort((x, y) => y.km - x.km);
}

// ---- povolání (jen muži – u žen fakta většinou popisují povolání manžela nebo otce) ----
export const POVOLANI = [
  ['sedlák', /sedl[áa]k|gruntovník|láník|statkář/],
  ['chalupník', /chalupník/],
  ['domkář', /domkář/],
  ['podruh, nájemník, nádeník', /podruh|nájemník|nádeník/],
  ['čeledín, služebný', /čeledín|služebn|pacholek|pastýř/],
  ['dělník', /dělník/],
  ['švec', /švec|ševc/],
  ['tkadlec', /tkadlec|tkalc/],
  ['krejčí', /krejčí/],
  ['mlynář', /mlynář/],
  ['kovář', /kovář/],
  ['tesař, zedník', /tesař|zedník/],
  ['hospodský', /hospodsk|hostinsk|šenkýř/],
  ['hajný, myslivec', /hajn[ýí]|myslivec|myslivc/],
  ['šafář', /šafář/],
];
export function povolani(people) {
  const men = Object.values(people).filter((p) => p.k > 1 && p.sex !== 'F' && p.st !== 'unk');
  return POVOLANI.map(([t, re]) => ({
    t,
    xs: men.filter((p) => p.facts.some((f) => !/^[*×]/.test(f) && re.test(f.toLowerCase()))),
  })).filter((x) => x.xs.length);
}

// ---- domy, kde žilo víc generací (stejná obec a stejné číslo popisné) ----
export function domy(people) {
  const m = new Map();
  for (const p of Object.values(people)) {
    if (p.k < 2 || p.st === 'unk') continue;
    for (const r of residences(p)) for (const cp of r.cp) {
      const key = `${r.name} čp. ${cp}`;
      if (!m.has(key)) m.set(key, []);
      m.get(key).push(p);
    }
  }
  return [...m.entries()]
    .map(([dum, ps]) => ({ dum, ps: ps.sort((a, b) => b.gen - a.gen || a.k - b.k), gens: new Set(ps.map((p) => p.gen)).size }))
    .filter((x) => x.gens >= 2)
    .sort((a, b) => b.gens - a.gens || b.ps.length - a.ps.length || a.dum.localeCompare(b.dum, 'cs'));
}

// ---- vojáci a gramotnost ----
const VOJNA = /vojá[kc]|vojsk|pluk|kapitulant|vysloužil|invalid|záložník|legion|odveden/i;
export function vojaci(people) {
  return Object.values(people).filter((p) => p.k > 1 && p.st !== 'unk').map((p) => {
    const tag = p.facts.find((f) => /^vojna\s*:/i.test(f));
    const f = tag ? tag.replace(/^vojna\s*:\s*/i, '') : p.sex !== 'F' ? p.facts.find((x) => !/^[*×†]/.test(x) && VOJNA.test(x)) : null;
    return f ? { p, text: f.split(' – ')[0] } : null;
  }).filter(Boolean).sort((a, b) => a.p.k - b.p.k);
}
export function gramotnost(people) {
  const podpis = [], krizky = [];
  for (const p of Object.values(people)) {
    if (p.k < 2 || p.st === 'unk') continue;
    const tag = p.facts.find((f) => /^gramotnost\s*:/i.test(f));
    const t = tag ? tag.toLowerCase() : [...p.facts, p.note || ''].join(' ').toLowerCase();
    if (tag ? /křížk|neuměl/.test(t) : /podepsal[a]?\s+(se\s+)?(třemi\s+)?křížk|psát neuměl/.test(t)) krizky.push(p);
    else if (tag ? /podpis|uměl/.test(t) : /vlastní rukou|vlastnoruč/.test(t)) podpis.push(p);
  }
  const byK = (a, b) => a.k - b.k;
  return { podpis: podpis.sort(byK), krizky: krizky.sort(byK) };
}
