#!/usr/bin/env bash
# Nasazení rodinného webu na NUC → https://rodokmen.peterka.cloud
# Sestaví web (npm run data --nasazeni + build), nahraje dist/ do /var/www/rodokmen.peterka.cloud/public
# a zapíše otisk hesla (prihlaseni.odpoved z data/web.json) do heslo.map, kterou čte nginx (viz nuc-nginx.conf).
set -euo pipefail
cd "$(dirname "$0")/web"

HOST=nuc
DEST=/var/www/rodokmen.peterka.cloud
URL=https://rodokmen.peterka.cloud

# příznaky „hledat potomky“ označené na webu → data/potomci.json (web je ukáže, výzkum podle nich hledá potomky)
if ssh "$HOST" "cat $DEST/stav/potomci.json" > ../data/potomci.json.novy 2>/dev/null && [ -s ../data/potomci.json.novy ]; then
	mv ../data/potomci.json.novy ../data/potomci.json
else
	rm -f ../data/potomci.json.novy
	[ -f ../data/potomci.json ] || echo '{}' > ../data/potomci.json
fi

npm run data -- --nasazeni
npm run build

# otisk hesla z vygenerovaného nginx.conf (řádek  "<sha256>" 1;) – bez něj by web byl otevřený všem.
# Na NUC jde jako regulární výraz "~^<sha256>$" 1; (proč, viz nuc-nginx.conf).
MAPA=$(grep -oE '^[[:space:]]*"[0-9a-f]{64}" 1;' nginx.conf | sed -E 's/^[[:space:]]*"([0-9a-f]{64})" 1;/"~^\1$" 1;/') || {
	echo "web/nginx.conf neobsahuje otisk hesla (prihlaseni.odpoved v data/web.json) – nenasazuji." >&2
	exit 1
}

ssh "$HOST" "mkdir -p $DEST/public"
rsync -a --delete --chmod=D755,F644 dist/ "$HOST:$DEST/public/"
# API pro příznaky (PHP 8.3) a jeho data mimo public – zapisuje do nich PHP (web-rodokmen)
ssh "$HOST" "mkdir -p $DEST/api $DEST/stav && chown web-rodokmen:web-rodokmen $DEST/stav && if [ ! -f $DEST/stav/potomci.json ]; then echo '{}' > $DEST/stav/potomci.json; fi && chown web-rodokmen:web-rodokmen $DEST/stav/potomci.json"
ssh "$HOST" "cat > $DEST/api/potomci.php && chmod 644 $DEST/api/potomci.php" < ../nuc/potomci.php
printf '%s\n' "$MAPA" | ssh "$HOST" "cat > $DEST/heslo.map && chmod 644 $DEST/heslo.map && nginx -t -q && systemctl reload nginx"

# kontrola zvenku: bez přihlášení musí přijít přihlašovací stránka (401), ne obsah webu
kod=$(curl -s -o /dev/null -w '%{http_code}' "$URL/")
if [ "$kod" = "401" ]; then
	echo "Nasazeno → $URL (bez hesla vrací přihlášení, 401)"
else
	echo "POZOR: $URL/ bez přihlášení vrací $kod místo 401 – zkontroluj nginx!" >&2
	exit 1
fi
