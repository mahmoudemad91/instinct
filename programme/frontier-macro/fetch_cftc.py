"""Fetch the official COMEX gold Legacy Futures Only positioning fields."""
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

BASE = 'https://publicreporting.cftc.gov/resource/6dca-aqww.json'
FIELDS = 'report_date_as_yyyy_mm_dd,open_interest_all,noncomm_positions_long_all,noncomm_positions_short_all'
query = {'$select': FIELDS, '$where': "cftc_contract_market_code = '088691' AND report_date_as_yyyy_mm_dd between '2014-12-01T00:00:00' and '2025-12-31T23:59:59'", '$limit': '2000', '$order': 'report_date_as_yyyy_mm_dd'}
with urlopen(BASE + '?' + urlencode(query), timeout=30) as response:
    rows = json.load(response)
assert len(rows) == 579, f'Official extract differs from archived 579-row snapshot: got {len(rows)}'
assert {key for row in rows for key in row} == set(FIELDS.split(','))
assert len({row['report_date_as_yyyy_mm_dd'] for row in rows}) == len(rows)
Path(__file__).with_name('cftc-values.json').write_text(json.dumps(rows, indent=2) + '\n')
print(f'Fetched {len(rows)} official reports; then run audit.py to check the input join.')
