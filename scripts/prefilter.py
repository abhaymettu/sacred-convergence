import json, re
from collections import Counter

units = [json.loads(l) for l in open('units/units.jsonl')]

# Advice-shaped heuristics: imperatives, second-person instruction, modals of obligation,
# blessings/woes (macarisms are lessons), prohibitions, wisdom-conditionals.
PATTERNS = [
    r"\bthou shalt\b", r"\bshalt not\b", r"\bthou shalt not\b", r"\byou shall not\b",
    r"\bdo not\b", r"\bdon't\b", r"\bnever\b.{0,30}\b(give|take|speak|judge|lie|steal|kill|hate|fear|trust|follow)\b",
    r"\byou (should|must|ought|shall)\b", r"\byou (can|could|may) (not|never)\b",
    r"\blet (us|him|her|them|no man|not)\b", r"\blet your\b",
    r"\bblessed (is|are)\b", r"\bwoe (unto|to)\b",
    r"\bremember (to|that|the)\b", r"\bforget not\b", r"\bkeep (the|your|thy|his|my)\b",
    r"\blove (the|thy|your|one another|others|all)\b", r"\bhate (the|thy|evil|not)\b",
    r"\bjudge not\b", r"\bforgive\b", r"\bbe (not|ye|not ye|patient|kind|gentle|humble|still|strong|wise)\b",
    r"\bseek (the|ye|first|not)\b", r"\bask\b.{0,20}\bshall be given\b",
    r"\bgive (to|not|thanks|unto)\b", r"\bpraise\b", r"\bthank",
    r"\bput (away|off|on|not)\b", r"\babstain\b", r"\bavoid\b", r"\bflee\b", r"\bresist\b",
    r"\bhonou?r\b", r"\bobey\b", r"\bserve\b.{0,20}\b(god|the lord|others)\b",
    r"\bpray\b", r"\bfast\b.{0,10}\bnot\b", r"\bmeditate\b", r"\bbe mindful\b",
    r"\bguard (your|thy|the|your heart)\b", r"\bwatch\b.{0,15}\band pray\b",
    r"\bif (a man|one|you|thou|anyone|he who|whoever)\b.{0,60}\b(shall|will|must|should|reap|receive|find|inherit)\b",
    r"\bwhoever\b", r"\bwhosoever\b", r"\bhe who\b", r"\bthe man who\b", r"\bone who\b",
    r"\bthe wise\b", r"\bthe fool\b", r"\ba wise man\b", r"\bfoolish\b",
    r"\bbetter (is|to|than|it is)\b", r"\bit is better\b",
    r"\btherefore\b.{0,30}\b(do|be|let|keep|hold|stand)\b",
    r"\bdesire not\b", r"\bcovet\b", r"\benvy\b", r"\banger\b.{0,20}\b(sin|not|rest)\b",
    r"\bspeak (not|the truth|evil)\b", r"\btruth\b.{0,20}\b(speak|love|walk)\b",
    r"\bwalk (in|not|humbly|worthy)\b", r"\bhold fast\b", r"\bstand fast\b",
    r"\btrain\b.{0,20}\b(child|yourself)\b", r"\bteach\b",
    r"\bgive thanks\b", r"\bbe content\b", r"\bcontentment\b", r"\bgratitude\b",
    r"\bcompassion\b", r"\bmerciful\b", r"\bkindness\b", r"\bpatient\b.{0,15}\b(all|with)\b",
]
RX = [re.compile(p, re.I) for p in PATTERNS]

def is_candidate(text):
    return any(r.search(text) for r in RX)

cand = []
stats = Counter(); tot = Counter()
for u in units:
    tot[u['tradition']] += 1
    if is_candidate(u['text']):
        cand.append(u); stats[u['tradition']] += 1

# dedupe GGS near-identical lines (refrains): keep first occurrence per normalized text within tradition
seen = set(); ded = []
for u in cand:
    key = (u['tradition'], re.sub(r'[^a-z ]', '', u['text'].lower())[:120])
    if key in seen: continue
    seen.add(key); ded.append(u)

print("candidates per tradition (of total):")
for t in tot:
    print(f"  {t:15s} {stats[t]:6d} / {tot[t]:6d}  ({100*stats[t]/tot[t]:.1f}%)")
print("total candidates:", len(cand), "-> after dedupe:", len(ded))
with open('units/candidates.jsonl','w') as f:
    for u in ded:
        f.write(json.dumps(u, ensure_ascii=False)+"\n")
