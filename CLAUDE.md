# Projekt rodokmenu

Tohle je projekt rodokmenu vedený skillem **rodokmen**. Na začátku každé konverzace:
1. Načti skill `rodokmen` (pokud ještě není načtený).
2. Přečti `data/STAV.md` – stav, pravidla a co je rozpracované – a konec `data/research_log.md`.
3. Pokračuj tam, kde se skončilo. Komunikuj česky, stručně a srozumitelně pro člověka bez zkušeností s genealogií a programováním.
4. Síť na weby archivů jen přes brzdu `tools/slusne.py` (vlastní skripty, curl), i v zadání pomocníků – viz skill, „Šetrně k archivům“.
5. Co by šlo ve skillu zlepšit (chyby nástrojů, nové archivy, nápady), zapisuj do `poznamky_pro_skill.md` – viz skill, sekce „Poznámky pro správce skillu“.

## Git – historie projektu
- Projekt je v gitu s remotem `origin` = privátní GitHub `Thomasoft/rodokmen.peterka.cloud` (větev `master`). Tomáš výslovně chce, aby Claude
  v tomhle projektu **commitoval sám** (3. 12. 2026) – výjimka z jeho globálního pravidla „commity dělám já“.
- Commituj po každém dokončeném kroku (kolo hledání, oprava dat, úprava webu), nejlépe těsně před `./nasadit_nuc.sh`,
  ať jde každá verze webu dohledat a vrátit.
- **Po každém commitu hned `git push`** (Tomáš 6. 12. 2026: „Jo, pushuj vždy“). Když push selže (síť, odmítnutí
  kvůli novějším commitům na GitHubu), nic nepřepisuj – napiš to Tomášovi.
- Do commitu dávej jen soubory, které jsi v tom kroku měnil (`git add <cesty>`, ne `git add -A`) – v projektu
  může zároveň pracovat víc sessions.
- Zpráva česky, krátce co a proč (např. „Kubalovi: křest Jakuba 1825 a příčiny smrti z Libníče“).
- **Bez podpisu Claude**: žádné `Co-Authored-By`, žádné zmínky o Claude/AI. Autor je Tomášova git identita.
- Nikdy `git push --force`, `git reset --hard`, přepisování historie (rebase, amend publikovaného) ani mazání větví
  bez Tomášova výslovného pokynu. Vracet změny přes `git revert` nebo nový commit.
