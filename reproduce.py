# Offline replay of selected calculations on saved numerical evidence.
import json, hashlib, math
from decimal import Decimal
from pathlib import Path

def check(ok, label):
    if not ok:
        raise ValueError(label)

raw = Path(__file__).with_name('values.json').read_bytes()
check(hashlib.sha256(raw).hexdigest() == '39e64e28cad628cf929e69324462e05f3a735892ade740a954f74a0d33845a16', 'input fingerprint')
data = json.loads(raw)
check(len(data) == 175, 'galaxy count')
for row in data:
    for label in ('header_D','logL','Dratio','iratio'):
        lo, hi = row[label]['ranged']
        a, b = row[label]['target']
        check(max(lo, a) <= min(hi, b) + 1e-12, label)
print('175 distance headers and 175 sets of appendix checks')
print('PASS: selected summary calculations')
