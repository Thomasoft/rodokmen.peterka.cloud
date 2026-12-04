// Bydliště osob pro přehledy: obce z data/mista.json (pole re = vzor, jak se obec píše v textu) a čísla popisná z faktů.
// Fakta o sňatku (×) se nepočítají – místo sňatku bývá jen fara. Čte se při sestavení webu (npm run build ve složce web).
import fs from 'node:fs';
import path from 'node:path';

const read = (f, def) => { try { return JSON.parse(fs.readFileSync(path.resolve(process.cwd(), '../data', f), 'utf8')); } catch { return def; } };
// vzor = pole re; když je to jen název obce končící samohláskou, vezme i skloňované tvary („Jelmo“ → „z Jelma“)
const pattern = (name, re) => (!re || re === name) && /[aeoyiíé]$/.test(name) && name.length > 4 ? `${name}|${name.slice(0, -1)}[aeouyě]` : re || name;
const mista = Object.entries(read('mista.json', {})).map(([name, e]) => [name, new RegExp(pattern(name, e.re))]);

/** Kotva obce na stránce /bydliste/ („Malá Chyška“ → „mala-chyska“). */
export const placeId = (name) => name.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
export const placeHref = (name) => `/bydliste/#${placeId(name)}`;
/** Údaje obce z data/mista.json (okres z popisu OpenStreetMap, hypotéza). */
const mistaData = read('mista.json', {});
/** Souřadnice obce { lat, lon }, nebo null. */
export const placeCoords = (name) => (mistaData[name]?.lat ? { lat: mistaData[name].lat, lon: mistaData[name].lon } : null);
export function placeInfo(name) {
  const e = mistaData[name] ?? {};
  const okres = e.osm?.match(/okres [^,]+/)?.[0] ?? (/Praha/.test(e.osm ?? '') ? 'Praha' : '');
  return { okres, hypoteza: !!e.hypoteza };
}

/** [{ name: 'Úsilné', cp: ['21', '31'] }, …] v pořadí, jak jdou fakta. */
export function residences(p) {
  const out = new Map();
  for (const f of p.facts) {
    if (f.startsWith('×')) continue;
    // úmrtí v nemocnici není bydliště (děda Stanislav žil v Olešníku, zemřel v budějovické nemocnici)
    if (f.startsWith('†') && /nemocnic|porodnic/.test(f)) continue;
    // výskyty obcí v textu; „Borku u Českých Budějovic“ – obec za „u …“ je jen upřesnění, ne bydliště
    const hits = [];
    for (const [name, re] of mista) {
      const g = new RegExp(re.source, 'g');
      for (const m of f.matchAll(g)) if (!/\su\s+(\S+\s+)?$/.test(f.slice(0, m.index))) hits.push({ name, i: m.index });
    }
    hits.sort((a, b) => a.i - b.i);
    for (const h of hits) if (!out.has(h.name)) out.set(h.name, { name: h.name, cp: [] });
    // číslo popisné patří k nejbližší obci před ním
    for (const c of f.matchAll(/čp\.\s*(\d+)/g)) {
      const h = hits.filter((x) => x.i < c.index).pop();
      const e = h && out.get(h.name);
      if (e && !e.cp.includes(c[1])) e.cp.push(c[1]);
    }
  }
  return [...out.values()];
}

/** Osoby označené na webu „hledat potomky“ – data/potomci.json (stahuje ho ../nasadit_nuc.sh z NUC). */
export const potomci = read('potomci.json', {});

/** Vedlejší větve – potomci dalších dětí označených předků (data/vetve.json). Jen pro stránku /vetve/,
 *  do stromu, statistik, zajímavostí ani zápisů se nepočítají. Formát:
 *  { "<slug předka>": { "uvod": "…", "osoby": [ { "id": "a1", "rodic": null | "<id>", "jmeno": "…", "roky": "1802–1870",
 *    "bydliste": "Jelmo čp. 4", "povolani": "…", "manzel": "…", "pozn": "…", "zdroje": [ { "popis": "…", "url": "…", "prepis": "…", "preklad": "…" } ] } ] } }
 *  rodic: null = dítě samotného předka (sourozenec našeho přímého předka), jinak id rodiče v seznamu. */
export const vetve = read('vetve.json', {});
