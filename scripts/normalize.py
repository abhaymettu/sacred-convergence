import json, re, os, html as ihtml

RAW = os.path.expanduser("~/convergence/raw")
OUT = os.path.expanduser("~/convergence/units/units.jsonl")
units = []
def add(tradition, source, ref, text):
    text = re.sub(r"\s+", " ", text).strip()
    if text:
        units.append({"id": f"{source}:{ref}", "tradition": tradition, "source": source, "ref": ref, "text": text})

# ---------- BIBLE (KJV, Gutenberg #10) ----------
# Header map keyed by EXACT TOC strings in this file.
BOOK_HEADERS = {
 "The First Book of Moses: Called Genesis":"Genesis","The Second Book of Moses: Called Exodus":"Exodus",
 "The Third Book of Moses: Called Leviticus":"Leviticus","The Fourth Book of Moses: Called Numbers":"Numbers",
 "The Fifth Book of Moses: Called Deuteronomy":"Deuteronomy","The Book of Joshua":"Joshua","The Book of Judges":"Judges",
 "The Book of Ruth":"Ruth","The First Book of Samuel":"1 Samuel","The Second Book of Samuel":"2 Samuel",
 "The First Book of the Kings":"1 Kings","The Second Book of the Kings":"2 Kings",
 "The First Book of the Chronicles":"1 Chronicles","The Second Book of the Chronicles":"2 Chronicles",
 "Ezra":"Ezra","The Book of Nehemiah":"Nehemiah","The Book of Esther":"Esther","The Book of Job":"Job",
 "The Book of Psalms":"Psalms","The Proverbs":"Proverbs","Ecclesiastes":"Ecclesiastes",
 "The Song of Solomon":"Song of Solomon",
 "The Book of the Prophet Isaiah":"Isaiah","The Book of the Prophet Jeremiah":"Jeremiah",
 "The Lamentations of Jeremiah":"Lamentations","The Book of the Prophet Ezekiel":"Ezekiel",
 "The Book of Daniel":"Daniel","Hosea":"Hosea","Joel":"Joel","Amos":"Amos","Obadiah":"Obadiah","Jonah":"Jonah",
 "Micah":"Micah","Nahum":"Nahum","Habakkuk":"Habakkuk","Zephaniah":"Zephaniah","Haggai":"Haggai",
 "Zechariah":"Zechariah","Malachi":"Malachi",
 "The Gospel According to Saint Matthew":"Matthew","The Gospel According to Saint Mark":"Mark",
 "The Gospel According to Saint Luke":"Luke","The Gospel According to Saint John":"John",
 "The Acts of the Apostles":"Acts","The Epistle of Paul the Apostle to the Romans":"Romans",
 "The First Epistle of Paul the Apostle to the Corinthians":"1 Corinthians",
 "The Second Epistle of Paul the Apostle to the Corinthians":"2 Corinthians",
 "The Epistle of Paul the Apostle to the Galatians":"Galatians","The Epistle of Paul the Apostle to the Ephesians":"Ephesians",
 "The Epistle of Paul the Apostle to the Philippians":"Philippians","The Epistle of Paul the Apostle to the Colossians":"Colossians",
 "The First Epistle of Paul the Apostle to the Thessalonians":"1 Thessalonians",
 "The Second Epistle of Paul the Apostle to the Thessalonians":"2 Thessalonians",
 "The First Epistle of Paul the Apostle to Timothy":"1 Timothy","The Second Epistle of Paul the Apostle to Timothy":"2 Timothy",
 "The Epistle of Paul the Apostle to Titus":"Titus","The Epistle of Paul the Apostle to Philemon":"Philemon",
 "The Epistle of Paul the Apostle to the Hebrews":"Hebrews","The General Epistle of James":"James",
 "The First Epistle General of Peter":"1 Peter","The Second General Epistle of Peter":"2 Peter",
 "The First Epistle General of John":"1 John","The Second Epistle General of John":"2 John",
 "The Third Epistle General of John":"3 John","The General Epistle of Jude":"Jude",
 "The Revelation of Saint John the Divine":"Revelation"}
raw_txt = open(f"{RAW}/bible_kjv_gutenberg.txt", encoding="utf-8", errors="replace").read()
blines = raw_txt.splitlines()
# body starts at 2nd occurrence of the Genesis header
occ = [i for i, ln in enumerate(blines) if ln.strip() == "The First Book of Moses: Called Genesis"]
body_start = occ[1]
# find body region per book: header line indices in body
hidx = [(i, BOOK_HEADERS[ln.strip()]) for i, ln in enumerate(blines) if i >= body_start and ln.strip() in BOOK_HEADERS]
# NOTE: 'The First Book of the Kings' also appears as a subtitle inside the 1 Samuel header block;
# disambiguate: a header line only counts if within previous 3 lines there is no other header.
filtered = []
for i, name in hidx:
    if filtered and i - filtered[-1][0] <= 4:
        continue  # subtitle line immediately after real header
    filtered.append((i, name))
# verse-marker split with sequential validation per book
mark_re = re.compile(r"(\d+):(\d+)\s")
n_bible = 0; gaps = 0
for k, (hi, bname) in enumerate(filtered):
    region_end = filtered[k+1][0] if k+1 < len(filtered) else len(blines)
    body = " ".join(l.strip() for l in blines[hi+1:region_end])
    if "End of the Project Gutenberg" in body:
        body = body.split("End of the Project Gutenberg")[0]
    marks = [(m.start(), int(m.group(1)), int(m.group(2)), m.end()) for m in mark_re.finditer(body)]
    if not marks: continue
    # walk: expect sequence 1:1,1:2,.. then (c+1):1
    accepted = []
    exp = (1, 1); mi = 0
    # find first 1:1
    while mi < len(marks) and (marks[mi][1], marks[mi][2]) != (1, 1):
        mi += 1
    if mi >= len(marks): continue
    while mi < len(marks):
        pos, c, v, m_end = marks[mi]
        if (c, v) == exp:
            accepted.append((pos, c, v, m_end)); exp = (c, v + 1); mi += 1
        elif (c, v) == (exp[0] + 1, 1):
            accepted.append((pos, c, v, m_end)); exp = (c, 2); mi += 1
        elif (c, v) == exp[0:1] + (exp[1] - 1,) or (c, v) <= exp and (c, v) != exp:
            mi += 1  # duplicate/out-of-order marker inside text, skip
        elif c == exp[0] and v > exp[1]:
            gaps += v - exp[1]; accepted.append((pos, c, v, m_end)); exp = (c, v + 1); mi += 1
        elif c > exp[0] and v == 1:
            gaps += 1; accepted.append((pos, c, v, m_end)); exp = (c, 2); mi += 1
        else:
            mi += 1
    for j, (pos, c, v, m_end) in enumerate(accepted):
        txt_end = accepted[j+1][0] if j+1 < len(accepted) else len(body)
        add("christianity", "bible_kjv", f"{bname} {c}:{v}", body[m_end:txt_end])
        n_bible += 1
print("bible units:", n_bible, "verse-gap events:", gaps)

# ---------- QURAN (Sahih International, alquran.cloud) ----------
d = json.load(open(f"{RAW}/quran_sahih_alqurancloud.json"))
for s in d["data"]["surahs"]:
    for a in s["ayahs"]:
        add("islam", "quran_sahih", f"{s['number']}:{a['numberInSurah']}", a["text"])
print("quran units:", sum(1 for u in units if u['source']=='quran_sahih'))

# ---------- TANAKH (Sefaria, JPS) ----------
tag_re = re.compile(r"<[^>]+>")
foot_re = re.compile(r"<i class=\"footnote\">.*?</i>", re.S)
n = 0
for fn in sorted(os.listdir(f"{RAW}/sefaria_tanakh")):
    b = fn[:-5].replace("_", " ")
    d = json.load(open(f"{RAW}/sefaria_tanakh/{fn}"))
    for ci, chap in enumerate(d.get("text") or [], 1):
        if isinstance(chap, str): chap = [chap]
        for vi, v in enumerate(chap, 1):
            t = foot_re.sub("", v); t = tag_re.sub("", t); t = ihtml.unescape(t)
            add("judaism", "tanakh_sefaria", f"{b} {ci}:{vi}", t); n += 1
print("tanakh units:", n)

# ---------- GITA (gita/gita dataset, Gambirananda) ----------
verses = json.load(open(f"{RAW}/gita_verse_api.json"))
trans = json.load(open(f"{RAW}/gita_translations.json"))
gamb = {t["verse_id"]: t["description"] for t in trans if t["authorName"] == "Swami Gambirananda"}
for v in verses:
    t = gamb.get(v["id"], "")
    add("hinduism", "gita_gambirananda", f"{v['chapter_number']}.{v['verse_number']}", t)
print("gita units:", sum(1 for u in units if u['source']=='gita_gambirananda'))

# ---------- DHAMMAPADA (Muller, Gutenberg #2017) ----------
txt = open(f"{RAW}/dhammapada_gutenberg_2017.txt", encoding="utf-8", errors="replace").read().splitlines()
body = False; cur_ref = None; cur_txt = []; chap = None
vre2 = re.compile(r"^(\d+(?:\s*,\s*\d+)*)\.\s+(.*)$")
def flush2():
    global cur_ref, cur_txt
    if cur_ref and cur_txt:
        add("buddhism", "dhammapada_muller", cur_ref, " ".join(cur_txt))
    cur_ref = None; cur_txt = []
lastv = 0
for ln in txt:
    s = ln.strip()
    if not body:
        if s.startswith("Chapter 1: The Twin Verses") : pass
        if s == "THE DHAMMAPADA": body = True
        continue
    if s.startswith("End of the Project Gutenberg") or s.startswith("INDEX"): break
    mch = re.match(r"^Chapter (\d+):", s)
    if mch: flush2(); chap = mch.group(1); continue
    m = vre2.match(s)
    if m:
        flush2(); cur_ref = f"ch{chap}v{m.group(1)}"; cur_txt = [m.group(2)]; lastv = int(m.group(1).split(',')[-1])
    elif cur_ref is not None:
        cur_txt.append(s)
flush2()
print("dhammapada units:", sum(1 for u in units if u['source']=='dhammapada_muller'), "last verse num:", lastv)

# ---------- TAO TE CHING (Legge, Gutenberg #216) ----------
ttc_raw = open(f"{RAW}/tao_te_ching_legge_gutenberg.txt", encoding="utf-8", errors="replace").read()
tlines = [l.rstrip() for l in ttc_raw.splitlines()]
t0 = next(i for i, l in enumerate(tlines) if l.strip() == "PART 1.")
tend_i = next(i for i, l in enumerate(tlines) if l.strip().startswith("*** END OF"))
bl = [l.strip() for l in tlines[t0+1:tend_i] if l.strip() and l.strip() != "PART II."]
# find chapter start line indices, sequential with lookahead disambiguation
def has_num1_form(n, frm):
    for j in range(frm, min(frm+60, len(bl))):
        if re.match(rf"^{n}\.\s+1\.\s", bl[j]):
            return True
        m2 = re.match(r"^(\d+)\.", bl[j])
        if m2 and int(m2.group(1)) > n:
            return False
    return False
ch_starts = []  # (line_idx, chapter_num, para1_inline)
exp = 1
i = 0
while i < len(bl) and exp <= 81:
    s = bl[i]
    m_full = re.match(rf"^(?:Ch\.\s*)?{exp}\.\s+1\.\s+(.*)$", s)
    m_bare = re.match(rf"^{exp}\.$", s)
    m_amb = re.match(rf"^{exp}\.\s+(?!1\.\s)(.*)$", s)
    if m_full:
        ch_starts.append((i, exp, True)); exp += 1; i += 1; continue
    if m_bare:
        ch_starts.append((i, exp, False)); exp += 1; i += 1; continue
    if m_amb and not has_num1_form(exp, i+1):
        ch_starts.append((i, exp, False)); exp += 1; i += 1; continue
    i += 1
print("ttc chapters found:", len(ch_starts), "expected 81")
for k, (li, cn, has_p1) in enumerate(ch_starts):
    ce = ch_starts[k+1][0] if k+1 < len(ch_starts) else len(bl)
    seg = bl[li:ce]
    if has_p1:
        first = re.match(rf"^(?:Ch\.\s*)?{cn}\.\s+1\.\s+(.*)$", seg[0]).group(1)
        rest = seg[1:]
    else:
        first = re.sub(rf"^(?:Ch\.\s*)?{cn}\.\s*", "", seg[0])
        rest = seg[1:]
    # split remaining paragraphs: "M. " at line start, sequential from 2
    paras = [first]
    cur = [first]
    pexp = 2
    for s in rest:
        mp = re.match(rf"^(\d+)\.\s+(.*)$", s)
        if mp and int(mp.group(1)) == pexp:
            paras.append(mp.group(2)); cur = [mp.group(2)]; pexp += 1
        else:
            cur[-1] = cur[-1] + " " + s
    paras = cur  # cur holds all paragraph accumulators? no; rebuild below
    # rebuild properly
    paras = []
    pexp = 2
    paras.append(first)
    for s in rest:
        mp = re.match(r"^(\d+)\.\s+(.*)$", s)
        if mp and int(mp.group(1)) == pexp:
            paras.append(mp.group(2)); pexp += 1
        else:
            paras[-1] = paras[-1] + " " + s
    for j, p in enumerate(paras, 1):
        add("taoism", "tao_te_ching_legge", f"ch{cn}p{j}", p)

# ---------- GURU GRANTH SAHIB (Khalsa translation via gurbanipath/BaniDB) ----------
n = 0
for ln in open(f"{RAW}/ggs_verses.jsonl"):
    v = json.loads(ln)
    if v.get("english"):
        add("sikhism", "ggs_khalsa", f"ang{v['ang']}.{v['line']}", v["english"]); n += 1
print("ggs units:", n)

# ---------- MEDITATIONS (Casaubon, Gutenberg #2680) ----------
med_raw = open(f"{RAW}/meditations_gutenberg.txt", encoding="utf-8", errors="replace").read()
mlines = med_raw.splitlines()
books = {"FIRST":1,"SECOND":2,"THIRD":3,"FOURTH":4,"FIFTH":5,"SIXTH":6,"SEVENTH":7,"EIGHTH":8,"NINTH":9,"TENTH":10,"ELEVENTH":11,"TWELFTH":12}
rom_list = ["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII","XIII","XIV","XV","XVI","XVII","XVIII","XIX","XX","XXI","XXII","XXIII","XXIV","XXV","XXVI","XXVII","XXVIII","XXIX","XXX","XXXI","XXXII","XXXIII","XXXIV","XXXV","XXXVI","XXXVII","XXXVIII","XXXIX","XL","XLI","XLII","XLIII","XLIV","XLV","XLVI","XLVII","XLVIII","XLIX","L","LI","LII","LIII","LIV","LV","LVI","LVII","LVIII","LIX","LX"]
rom = {r: i+1 for i, r in enumerate(rom_list)}
m0 = next(i for i, l in enumerate(mlines) if l.strip() == "THE FIRST BOOK")
mlines2 = []
for l in mlines[m0:]:
    if l.strip().startswith("End of the Project Gutenberg") or l.strip().startswith("*** END OF"):
        break
    mlines2.append(l.strip())
# find book header line positions
bh = [(i, books[l[4:-5]]) for i, l in enumerate(mlines2) if re.match(r"^THE (\w+) BOOK$", l) and l[4:-5] in books]
for k, (bi, bnum) in enumerate(bh):
    be = bh[k+1][0] if k+1 < len(bh) else len(mlines2)
    btext = " ".join(mlines2[bi+1:be])
    sm = [(m.start(), m.group(1), m.end()) for m in re.finditer(r"\b([IVXLC]{1,7})\.\s+", btext)]
    secs = []
    e = 0
    for pos, r, send in sm:
        if rom.get(r, -1) == e + 1:
            secs.append((pos, r, send)); e += 1
    print(f"meditations book {bnum}: {len(secs)} sections (last {secs[-1][1] if secs else '-'})")
    for j, (pos, r, send) in enumerate(secs):
        se = secs[j+1][0] if j+1 < len(secs) else len(btext)
        add("stoic_control", "meditations_casaubon", f"bk{bnum}s{rom[r]}", btext[send:se])

# ---------- EPICTETUS (Gutenberg #10661): Discourses selection + Enchiridion ----------
txt = open(f"{RAW}/enchiridion_gutenberg.txt", encoding="utf-8", errors="replace").read().splitlines()
# Enchiridion part starts at line containing 'THE ENCHEIRIDION, OR MANUAL.' (body, not TOC)
idx = [i for i,ln in enumerate(txt) if ln.strip().startswith("THE ENCHEIRIDION, OR MANUAL")]
body_i = idx[-1]
sec_re2 = re.compile(r"^([IVXLC]+)\.$")
cur_ref = None; cur_txt = []
def flush5(srcname):
    global cur_ref, cur_txt
    if cur_ref and cur_txt:
        add("stoic_control", srcname, cur_ref, " ".join(cur_txt))
    cur_ref = None; cur_txt = []
secn = 0
for ln in txt[body_i+1:]:
    s = ln.strip()
    if s.startswith("End of the Project Gutenberg"): break
    m = sec_re2.match(s)
    if m and m.group(1) in rom:
        flush5("enchiridion"); secn += 1; cur_ref = f"ench{rom[m.group(1)]}"; cur_txt = []
    elif cur_ref is not None:
        cur_txt.append(s)
flush5("enchiridion")
print("enchiridion units:", sum(1 for u in units if u['source']=='enchiridion'))
# Discourses selection: ALL-CAPS headings between line 148 and encheiridion start
head_re = re.compile(r"^[A-Z][A-Z ',;\-\.():\u2014]{10,}$")
cur_ref = None; cur_txt = []; hn = 0
head_re2 = re.compile(r"^[A-Z][A-Z ',;.():\u2014\-]{8,}$")
for ln in txt[148:body_i]:
    st = ln.strip()
    if st.startswith("A SELECTION FROM THE DISCOURSES"):
        continue
    if head_re2.match(st):
        if cur_ref is None or cur_txt:
            flush5("epictetus_discourses"); hn += 1; cur_ref = f"disc{hn}"; cur_txt = []
        continue  # heading line (or wrapped heading continuation): drop from text
    elif cur_ref is not None:
        cur_txt.append(st)
flush5("epictetus_discourses")
print("discourses units:", sum(1 for u in units if u['source']=='epictetus_discourses'))

with open(OUT, "w") as f:
    for u in units:
        f.write(json.dumps(u, ensure_ascii=False) + "\n")
print("TOTAL UNITS:", len(units))
from collections import Counter
print(Counter(u["tradition"] for u in units))
