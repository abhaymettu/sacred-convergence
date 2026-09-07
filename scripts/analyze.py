"""Phase 3: deterministic stats + figure. Run after extraction + classification land."""
import json, re, sys
from collections import Counter, defaultdict

UNITS = 'units/units.jsonl'
EXTRACT = 'lane/extraction_results.jsonl'
CLASSIFY = 'lane/classification_results.jsonl'
THEMES = 'lane/themes.json'

units = {u['id']: u for u in (json.loads(l) for l in open(UNITS))}
extr = {e['id']: e for e in (json.loads(l) for l in open(EXTRACT))}
advice_ids = [i for i, e in extr.items() if e.get('is_advice') and e.get('gist')]
themes = json.load(open(THEMES))
assign = {}
for l in open(CLASSIFY):
    r = json.loads(l)
    assign[r['id']] = r.get('themes', [])

# base rates per tradition
trad_total = Counter(); trad_candidates = Counter(); trad_advice = Counter()
cand_ids = set(json.loads(l)['id'] for l in open('units/candidates.jsonl'))
for i, u in units.items():
    trad_total[u['tradition']] += 1
    if i in cand_ids: trad_candidates[u['tradition']] += 1
    if i in extr and extr[i].get('is_advice'): trad_advice[u['tradition']] += 1

# OT-shared content: bible books shared with Tanakh
OT_BOOKS = set("Genesis Exodus Leviticus Numbers Deuteronomy Joshua Judges 1 Samuel 2 Samuel 1 Kings 2 Kings 1 Chronicles 2 Chronicles Ezra Nehemiah Esther Job Psalms Proverbs Ecclesiastes Song of Solomon Isaiah Jeremiah Lamentations Ezekiel Daniel Hosea Joel Amos Obadiah Jonah Micah Nahum Habakkuk Zephaniah Haggai Zechariah Malachi".split())
NT_BOOKS = set("Matthew Mark Luke John Acts Romans 1 Corinthians 2 Corinthians Galatians Ephesians Philippians Colossians 1 Thessalonians 2 Thessalonians 1 Timothy 2 Timothy Titus Philemon Hebrews James 1 Peter 2 Peter 1 John 2 John 3 John Jude Revelation".split())
def is_nt(uid):
    u = units[uid]
    if u['source'] != 'bible_kjv': return False
    parts = u['ref'].rsplit(' ', 1)[0]
    return parts in NT_BOOKS
def is_ot(uid):
    u = units[uid]
    return u['source'] == 'bible_kjv' and u['ref'].rsplit(' ', 1)[0] in OT_BOOKS

# theme x tradition counts
tt = defaultdict(Counter)
for i, ths in assign.items():
    if i not in extr or not extr[i].get('is_advice'): continue
    tr = units[i]['tradition']
    for t in set(ths):
        tt[t][tr] += 1

TRADITIONS = ['christianity','judaism','islam','hinduism','buddhism','taoism','sikhism','stoic_control']
RELIGIONS = [t for t in TRADITIONS if t != 'stoic_control']

rows = []
for th in themes:
    tid = th['theme_id']; c = tt.get(tid, Counter())
    cov = {t: c.get(t, 0) for t in TRADITIONS}
    n_religions = sum(1 for t in RELIGIONS if cov[t] > 0)
    rows.append({'theme_id': tid, 'name': th['name'], 'coverage': cov,
                 'n_religions': n_religions,
                 'in_all_religions': n_religions == len(RELIGIONS) if False else n_religions == len(RELIGIONS),
                 'total': sum(cov.values())})
rows.sort(key=lambda r: (-r['n_religions'], -r['total']))
# (stats written below, after nt_only computed)

# NT-only christianity coverage per theme (independence check vs judaism)
nt_counts = defaultdict(int)
for i, ths in assign.items():
    if i not in extr or not extr[i].get('is_advice'): continue
    if is_nt(i):
        for t in set(ths): nt_counts[t] += 1
for r in rows:
    r['christianity_nt_only'] = nt_counts.get(r['theme_id'], 0)
json.dump({'per_tradition': {'total_units': dict(trad_total), 'candidates': dict(trad_candidates), 'advice': dict(trad_advice)},
           'themes': rows}, open('analysis/theme_stats.json', 'w'), indent=1)

for r in rows[:40]:
    print(f"{r['n_religions']}/7 religions  total={r['total']:5d}  {r['name']}")
