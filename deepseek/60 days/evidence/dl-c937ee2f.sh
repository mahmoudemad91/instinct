#!/bin/bash
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
CJ=/tmp/cj_main.txt
[ -s "$CJ" ] || curl -s -m 40 -A "$UA" -H 'Accept-Language: en-US,en;q=0.9' -c "$CJ" 'https://www.histdata.com/' -o /dev/null
P=$1; shift
lp=$(echo "$P" | tr 'A-Z' 'a-z')
for Y in "$@"; do
  OUT="/workspace/fx/zips/${P}${Y}.zip"
  if [ -s "$OUT" ] && file "$OUT" | grep -q Zip; then echo "skip $P$Y"; continue; fi
  REF="https://www.histdata.com/download-free-forex-historical-data/?/ascii/1-minute-bar-quotes/$lp/$Y"
  curl -s -m 60 -A "$UA" -H 'Accept-Language: en-US,en;q=0.9' -b "$CJ" -c "$CJ" "$REF" -o /tmp/pg_$P$Y.html
  tk=$(grep -o 'id="tk" value="[^"]*"' /tmp/pg_$P$Y.html | grep -o '[a-f0-9]\{32\}' | head -1)
  if [ -z "$tk" ]; then echo "NOTOKEN $P$Y"; continue; fi
  curl -s -m 120 -A "$UA" -H 'Accept-Language: en-US,en;q=0.9' -b "$CJ" -c "$CJ" -e "$REF" \
    -d "tk=$tk" -d "date=$Y" -d "datemonth=$Y" -d "platform=ASCII" -d "timeframe=M1" -d "fxpair=$P" \
    'https://www.histdata.com/get.php' -o "$OUT"
  if [ -s "$OUT" ] && file "$OUT" | grep -q Zip; then echo "OK $P$Y $(stat -c%s "$OUT")"; else echo "FAIL $P$Y $(stat -c%s "$OUT" 2>/dev/null)"; rm -f "$OUT"; fi
  sleep 1
done
