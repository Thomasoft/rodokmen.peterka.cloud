// Data exported from the research repo by tools/export_web.py (re-run `npm run data` after changes).
import site from '../data/site.json';

export const { people, families, lines, stats, issues, hypotheses, docs, config } = site;
/** Počet rodů slovem pro nadpisy („Osm rodů“). */
export const linesTitle = (n) => (['Žádný rod', 'Jeden rod', 'Dva rody', 'Tři rody', 'Čtyři rody', 'Pět rodů', 'Šest rodů', 'Sedm rodů', 'Osm rodů'][n] ?? `${n} rodů`);
export const root = people[site.root];
export const records = Object.fromEntries(site.records.map((r) => [r.key, r]));
export const recordList = site.records;
export const byK = Object.fromEntries([
  ...Object.values(people).map((p) => [p.k, p]),
  ...Object.entries(site.aliases ?? {}).map(([k, slug]) => [Number(k), people[slug]]),
]);
export const lineByK = Object.fromEntries(Object.values(lines).map((l) => [l.k, l]));

export const href = {
  person: (slug) => `/osoba/${slug}/`,
  family: (id) => `/rodina/${id}/`,
  line: (slug) => `/rod/${slug}/`,
  record: (key) => `/zdroj/${key}/`,
};

/** Sortable number from dates like "12. 5. 1811", "3/1867", "12/1790", "1797". */
export function dateKey(date) {
  const y = (date.match(/\d{4}/) || ['9999'])[0];
  const parts = date.replace(y, '').match(/\d+/g) || [];
  const [d, m] = parts.length >= 2 ? [parts[0], parts[1]] : [0, parts[0] || 0];
  return Number(y) * 10000 + Number(m) * 100 + Number(d);
}

export const genName = (g) =>
  ['výchozí osoba', 'rodiče', 'prarodiče', 'praprarodiče'][g] ?? `${g}. generace (${'pra'.repeat(g - 1)}rodiče)`;

export const statusClass = (st) => ({ doc: 'st-doc', prob: 'st-prob', fam: 'st-fam', mh: 'st-mh' })[st] ?? 'st-unk';

// ---- vztah k osobě 1 vztažený k prarodiči, aby se v textech nepletly stejná jména („táta dědy Stanislava“) ----
/** 2. pád křestního jména („Stanislav“ → „Stanislava“, „Jiří“ → „Jiřího“, „Marta“ → „Marty“); stačí pro běžná česká jména. */
export function genitiv(jm, zena) {
  if (!jm) return jm;
  if (zena) {
    if (/e$/.test(jm)) return jm;                                   // Marie, Rozálie
    if (/[žščřcjďťň]a$/.test(jm)) return jm.slice(0, -1) + 'e';      // Dáša → Dáše
    if (/a$/.test(jm)) return jm.slice(0, -1) + 'y';                // Marta → Marty, Anna → Anny
    return jm;
  }
  if (jm === 'Zdeněk') return 'Zdeňka';
  if (/[íý]$/.test(jm)) return jm + 'ho';                           // Jiří → Jiřího
  if (/a$/.test(jm)) return jm.slice(0, -1) + 'y';                  // Honza → Honzy
  if (/[žščřcj]$/.test(jm)) return jm + 'e';                        // Tomáš → Tomáše, Ondřej → Ondřeje
  if (/ek$/.test(jm)) return jm.slice(0, -2) + 'ka';                // Marek → Marka
  return jm + 'a';                                                  // Stanislav → Stanislava, Josef → Josefa
}
const genOf = (k) => Math.floor(Math.log2(k));
/** „táta“, „děda“, „praděda“, „prapraprababička“, od 4× pra číslem („5× praděda“). */
export function roleWord(steps, zena) {
  if (steps === 1) return zena ? 'máma' : 'táta';
  const base = zena ? 'babička' : 'děda';
  const n = steps - 2;
  return n <= 3 ? 'pra'.repeat(n) + base : `${n}× pra${base}`;
}
/** Vztah osoby srozumitelně: rodiče a prarodiče přímo („táta“, „babička“), starší přes prarodiče („děda dědy Stanislava“). */
export function vztah(p) {
  if (!p || p.k <= 1) return '';
  const g = genOf(p.k);
  const zena = p.k % 2 === 1;
  if (g <= 2) return roleWord(g, zena);
  const a = byK[p.k >> (g - 2)];
  if (!a) return p.rel;
  const az = a.k % 2 === 1;
  return `${roleWord(g - 2, zena)} ${az ? 'babičky' : 'dědy'} ${genitiv(a.name.split(' ')[0], az)}`;
}

// ---- zvláštní fakta osob (osoby.py → f): příčina smrti v „† …, příčina: …“, „postavení: …“, „význam: …“ ----
/** Skupiny příčin smrti pro statistiku – podle dobových i dnešních výrazů (pořadí rozhoduje). */
export const CAUSES = [
  ['Úraz a neštěstí', /neštěst|úraz|utonul|utopil|zabit|zamačk|zastřel|upálen|spadl|pád\b/],
  ['Porod a šestinedělí', /porod|šestined|omladnic/],
  ['Dětské nemoci (psotník, křeče)', /psotník|křeč|motolit|od narozen|nedonoš/],
  ['Srdce a mrtvice', /srdc|mrtvic|apoplex|ochrnut|mozk/],
  ['Rakovina a nádory', /(^|[\s„(])rak|nádor|karcinom/],
  ['Plicní nemoci (souchotiny, zápal plic)', /souchot|tuberkul|tbc|úbyt|plic|pneumon|chrlení|dýchav/],
  ['Nakažlivé nemoci (tyfus, cholera, neštovice…)', /cholera|tyf|horečk|neštovic|úplavic|spál|záškrt|spalničk|kašel|chřip|(^|\s)mor(\s|$)|zimnic/],
  ['Stáří a sešlost', /sešlost|stáří|staroba|marasm|věkem/],
  ['Vodnatelnost a vysílení', /vodnat|vysílen|vyčerpán/],
  ['Válka', /padl|válk|zraněn/],
];
export const causeCat = (c) => (CAUSES.find(([, re]) => re.test(String(c).toLowerCase())) || ['Jiná příčina'])[0];

/** Úmrtí z faktů osoby: text, příčina (z „příčina: …“, jinak z části za čárkou, kterou známe), skupina, věk. */
export function deathInfo(p) {
  const f = p.facts.find((x) => x.startsWith('†'));
  if (!f) return null;
  const body = f.replace(/^†\s*/, '');
  let cause = (body.match(/příčina:\s*(.+)$/i) || [])[1];
  if (!cause) cause = body.split(/,\s*/).slice(1).find((x) => CAUSES.some(([, re]) => re.test(x.toLowerCase())));
  let age = Number((body.match(/(\d+)\s*(?:\(\?\)\s*)?(?:let|roků|rok)\b/) || [])[1]) || null;
  const yy = String(p.years).match(/(\d{4})\s*–\s*(\d{4})/);
  if (!age && yy) age = Number(yy[2]) - Number(yy[1]);
  return { text: body, cause: cause ? cause.trim() : null, cat: cause ? causeCat(cause) : null, age, year: Number((body.match(/\d{4}/) || [])[0]) || null };
}

const LEVELS = [['zámožný', /^(zámožn|bohat|movit)/], ['střední', /^střed/], ['chudší', /^(chud|nemajet)/]];
/** „postavení: zámožný – sedlák, statek 40 korců“ → { level: 'zámožný', text }; „význam: rychtář obce“ → texty. */
export function standing(p) {
  const st = p.facts.filter((x) => /^postavení\s*:/i.test(x)).map((x) => x.replace(/^postavení\s*:\s*/i, ''));
  const vy = p.facts.filter((x) => /^význam\s*:/i.test(x)).map((x) => x.replace(/^význam\s*:\s*/i, ''));
  const level = st.length ? (LEVELS.find(([, re]) => re.test(st[0].toLowerCase())) || [null])[0] : null;
  return { status: st, level, notable: vy };
}
/** Fakta, která patří do „Práce a bydliště“ (bez značek * × † a bez postavení/významu). */
export const lifeFacts = (p) => p.facts.filter((f) => !/^[*×†]/.test(f) && !/^(postavení|význam)\s*:/i.test(f));
