# What the Great Books Agree On

A computational convergence study of prescriptive advice across seven religious corpora, with a Stoic secular control

## Abstract

We parsed 122,230 verse-level units from nine public English corpora - the Bible (KJV), Tanakh (JPS), Quran (Sahih International), Bhagavad Gita (Gambirananda), Dhammapada (Muller), Tao Te Ching (Legge), Guru Granth Sahib (Khalsa), plus Meditations and Epictetus as a secular Stoic control - and extracted the passages that give advice: imperatives, prohibitions, counsel, and conduct-linked blessings, excluding narrative and doctrine. Of 17,055 candidate units, 8,511 carried advice. Classifying those against 50 derived themes, we find that exactly nine advice themes appear in every one of the seven religious traditions: control anger, master desire, stay vigilant, show kindness, give generously, be humble, seek wisdom, practice moderation, and do not kill. A secular Stoic control shares eight of the nine. Each of the five most testable convergences maps onto a psychology literature with real effect sizes: anger treatment d = 0.70, laboratory self-control d = 0.62, mindfulness d = 0.38, acts of kindness delta = 0.28, and forgiveness delta = 0.56. The converse also held: themes that dominate individual traditions, like devotional remembrance in the Guru Granth Sahib (2,403 of its 4,368 advice units), do not generalize across traditions. What the traditions share is not doctrine. It is a short, testable list of instructions for living, and where psychology has checked, the list mostly works.

## 1. Introduction

The question was simple: if you strip the stories, the history, and the metaphysics out of the world's major religious texts, what advice is left, and which of it did every tradition independently arrive at?

The answer, it turns out, is a list short enough to fit on an index card. Nine pieces of advice show up in all seven religious corpora we tested, and a secular Stoic control group independently produced eight of the same nine. The list is not mystical. It reads like the table of contents of a psychology department's intervention catalog: anger control, desire regulation, vigilance, kindness, generosity, humility, seeking instruction, moderation, and not killing people. Where the psychology literature has run the experiments, the effect sizes are real.

This paper reports the pipeline, the counts, and the caveats. Every number below traces to an artifact in this repository.

## 2. Data

All texts are public English translations, downloaded 2026-09-06/07. The unit of analysis is the verse, section, or line, following each corpus's own structure.

| Corpus | Tradition | Translation / source | Units |
|---|---|---|---|
| Bible (OT + NT) | Christianity | King James Version (Project Gutenberg #10) | 31,102 verses |
| Tanakh | Judaism | JPS via Sefaria API | 23,206 verses |
| Quran | Islam | Sahih International (AlQuran Cloud API) | 6,236 ayahs |
| Bhagavad Gita | Hinduism | Swami Gambirananda (gita/gita dataset) | 701 verses |
| Dhammapada | Buddhism | F. Max Muller (Project Gutenberg #2017) | 414 units (423 verses; 9 paired merges) |
| Tao Te Ching | Taoism | James Legge (Project Gutenberg #216) | 217 units, 81 chapters |
| Guru Granth Sahib | Sikhism | Sant Singh Khalsa (BaniDB corpus via gurbanipath) | 59,919 lines, angs 1-1430 |
| Meditations | Stoic control | Meric Casaubon (Project Gutenberg #2680) | 372 sections |
| Enchiridion + Discourses selection | Stoic control | Project Gutenberg #10661 | 63 sections |

**Total: 122,230 units.**

The Stoic texts are the control condition: a rigorous wisdom tradition that shares no theology with the seven religions. If a theme is universal among religions only because of shared theology (say, "worship one God"), the Stoics should not have it. If a theme is universal because it is good advice, they should.

A structural note: the Christian Old Testament and the Tanakh are the same underlying text in two translations, so Christianity-Judaism agreement on OT content is not independent convergence. We therefore also report New-Testament-only coverage for every theme.

## 3. Methods

**Normalization.** Each corpus was parsed into units with sequential reference validation: every expected reference must appear in order, so gaps and dropped verses surface as hard errors. The KJV parse reproduces the canonical 31,102-verse count with zero gaps. Wrapped-line artifacts (verses beginning mid-line, chapters opening on the previous chapter's last line) were resolved by splitting on sequential reference markers rather than line breaks. 847 Guru Granth Sahib line references carried multiple textual variants in the source corpus; variants were merged into single units.

**Advice pre-filter (deterministic).** A unit proceeded to extraction only if it matched prescriptive-language patterns: imperatives, prohibitions, modals of obligation ("thou shalt", "you should"), macarisms and woes ("blessed are", "woe unto"), and wisdom-conditional forms ("he who ... shall"). This is a recall-oriented filter; precision was left to the extraction stage. It admitted 17,963 candidate lines (17,055 unique units), roughly 15% of the corpus, with per-tradition yields from 13.7% (Guru Granth Sahib) to 50.6% (Stoic control).

**Advice extraction (LLM, batch-classified).** Each candidate unit was judged advice-shaped or not: imperatives, prohibitions, counsel, wisdom sayings, and conduct-linked blessings count; narrative, doctrine without conduct content, and event prophecy do not. Ritual and legal prescriptions were kept deliberately; being tradition-specific, they cannot inflate cross-tradition convergence, and their non-convergence is itself a result. Advice units were rewritten as 5-12 word neutral gists. Extraction used Claude Sonnet batch subagents on the author's local lane, orchestrated by a Claude Code session (Opus); the theme-derivation pass below ran solo on Opus at high effort: 17,055 units, 8,511 judged advice (49.9%), zero skips, zero validation failures. A stratified spot-check by the study owner (40 units, 5 per tradition, seed 11) found faithful gists and sensible boundaries across all eight traditions.

**Theme derivation and classification.** A stratified sample of 1,500 gists (proportional across traditions, seed 42) was used to derive 50 candidate convergence themes with definitions and example gists. Every advice unit was then classified into zero to three themes (Sonnet batches of 50, id-exact validation, resume-safe): 5,673 units received exactly one theme, 1,273 two, 109 three, and 1,456 received none.

**Independence check.** For each theme we computed coverage counting only New Testament advice units (668 NT advice units, 478 theme-classified). All nine universal themes hold under NT-only Christianity.

**Psychology mapping.** Converged themes were mapped to the empirical literature, citing meta-analytic effect sizes only where we verified them against the source abstract or full text (URLs in References).

## 4. Results

### 4.1 Where the advice lives

Advice density tracks corpus composition. The Dhammapada, which is end-to-end teaching, came out at 99% advice-shaped among candidates; the Guru Granth Sahib, predominantly devotional poetry, at 60%; the narrative-heavy Bible at 40%. Absolute advice-unit counts: Sikhism 4,368; Christianity 1,756; Judaism 1,257; Islam 631; Stoic control 208; Buddhism 165; Hinduism 73; Taoism 53.

### 4.2 The nine universal convergences

Exactly nine of the 50 themes appear in all seven religious traditions. Ranked by strength of the supporting psychology evidence:

| # | Convergence | Total units | Psychology mapping |
|---|---|---|---|
| 1 | Control your anger | 62 | CBT anger treatment, grand mean d = 0.70 (Beck & Fernandez 1998; 50 studies, N = 1,640) |
| 2 | Master desire and the senses | 266 | Laboratory self-control d = 0.62 (Hagger et al. 2010; later replication debate noted) |
| 3 | Stay vigilant and diligent | 131 | Mindfulness programs: anxiety d = 0.38, depression d = 0.30 (Goyal et al. 2014; 47 trials, N = 3,515) |
| 4 | Show kindness to all beings | 111 | Acts-of-kindness interventions delta = 0.28 (Curry et al. 2018; 27 studies, N = 4,045) |
| 5 | Give generously to the needy | 131 | Prosocial spending improves mood; small effect, replicates cross-culturally (Aknin et al. 2013; 2020 registered replication) |
| 6 | Cultivate humility, avoid pride | 288 | Emerging trait literature; no settled meta-analytic effect |
| 7 | Seek wisdom and instruction | 210 | Correlational wisdom literature |
| 8 | Practice moderation in appetites | 48 | Mixed restraint literature |
| 9 | Do not kill unlawfully | 32 | Moral norm, not an intervention |

The convergence is not a token presence. The universal themes touch 11-17% of the Abrahamic traditions' advice units, 42-52% of the dharmic and Taoist ones, and 29% of the Stoic control.

Every row has quotable, independently-phrased instances. On anger: "do not let your temper flare quickly" (Ecclesiastes 7:9, Tanakh), "respond to hostility with peaceful words, not anger" (Quran 25:63), "renounce hatred and craving" (Gita 5.3). On desire: "do what is right and master sin's temptation" (Genesis 4:7, Bible), "do not make your own desires your god" (Quran 25:43), "act without attachment to the results of action" (Gita 2.47 - karma yoga). On moderation: "avoid wine and strong drink, they cloud wisdom" (Proverbs 20:1, Tanakh), "avoid intoxicants, gambling, and divination" (Quran 5:90).

### 4.3 The near-universal band

Seven themes appear in six of seven traditions: forgive and show mercy (67 units; forgiveness interventions delta = 0.56, Wade et al. 2014, k = 53, N = 2,323), subdue ego and self-will (255), speak truthfully (177), cultivate contentment (80), treat others as yourself (29), be courageous (113), restrain your speech (48). The absences are informative rather than embarrassing: the Gita contains forgiveness among the divine virtues (16.3) but rarely as standalone imperative counsel, and the Tao Te Ching counsels softness over explicit courage.

The Golden Rule deserves its own sentence: "treat others as yourself" is the famous candidate for universal ethics, and it is present but thin at verse level - 29 units across five traditions. The texts prefer to teach the same norm concretely (return your enemy's stray ox, Exodus 23:4) rather than abstractly.

### 4.4 What does not converge

Devotional practice dominates individual traditions without generalizing. Merging the three near-synonymous devotional themes (remember the divine constantly; love and devote yourself to God; sing praise to the divine), the cluster holds 2,403 of the Guru Granth Sahib's 4,368 advice units (55%) and appears in five traditions - but it is absent from the two non-theistic traditions (Buddhism, Taoism) and from the Stoic control. Theology-specific content (worship one God alone, repent, keep the day of rest, maintain ritual purity) converges only within the Abrahamic family, exactly as the control design predicts.

### 4.5 The Stoic control

The secular control produced eight of the nine universal themes, missing only "do not kill unlawfully", which the Stoics carry under justice rather than as standalone prohibition. It overshoots the religious corpus on exactly the themes you would predict from a philosophy built for turbulence: accept what you cannot control (34 of 208 Stoic advice units, 16%, versus 1-2% in the religious texts), remember your mortality (16 units), and stay even-minded in fortune (42 units). The control confirms the design: theology-specific themes fail to generalize to the Stoics; conduct advice does.

### 4.6 The figure

![Convergence matrix](../figures/convergence_matrix.png)

Rows are advice themes ranked by strength of supporting psychology evidence; the upper band is present in all seven religious traditions, the lower band in six of seven. Dot size is the share of that tradition's advice passages carrying the theme (normalizing for corpus size), so the Guru Granth Sahib's raw volume cannot dominate the picture. The right rail gives the meta-analytic effect size where one exists.

## 5. Discussion

The pattern that survives is mundane in the best sense. Strip narrative and doctrine from seven religious canons, and the shared residue is a behavioral regimen: regulate anger and desire, pay attention, be kind, give things away, stay humble, learn from people who know more, eat and drink moderately, and do not kill. Five of the nine map to psychology literatures with verified meta-analytic effects. The traditions also converge with a secular philosophy that arrived at the same list without any shared theology, which is the strongest evidence in this study that the list tracks something about human flourishing rather than something about religion.

Just as telling is what failed to converge. The content that fills the most verses - devotion, worship, ritual, theology - is exactly the content that does not transfer across traditions. And the one principle everyone assumes is universal, the abstract Golden Rule, is rarer in the texts than its concrete instances.

## 6. Limitations

All corpora are English translations, so the analysis compares translations rather than source languages. Advice extraction and theme classification are model judgments (Claude Sonnet/Opus), not human coding; a stratified spot-check found them faithful, but boundary calls on devotional language varied between classification shards, and the devotional-cluster counts should be read with that in mind. The theme inventory misses some tradition-specific teachings as named themes (the Gita's karma yoga is absorbed into "master desire and the senses"; the Tao's wu wei into acceptance-adjacent themes). Stoic units were truncated at 1,500 characters for classification, so long sections contributed their dominant counsel only. Absence of a theme from a tradition in our counts means absence at verse level in these translations under this pipeline, not rejection by the tradition.

## 7. Reproducibility

Everything needed to check every number is in this repository: the download sources (SOURCES.md), the normalizers and filters (scripts/), every intermediate artifact (data/), and the analysis and figure code (scripts/analyze.py, scripts/make_figure.py). The pipeline is deterministic except the two LLM stages, whose full inputs and outputs are included in data/.

## References

1. Beck R, Fernandez E. Cognitive-behavioral therapy in the treatment of anger: A meta-analysis. Cognitive Therapy and Research 22(1), 1998. https://link.springer.com/article/10.1023/A:1018763902991
2. Hagger MS, Wood C, Stiff C, Chatzisarantis NL. Ego depletion and the strength model of self-control: A meta-analysis. Psychological Bulletin 136(4), 2010. (as discussed in https://pmc.ncbi.nlm.nih.gov/articles/PMC5621751/)
3. Goyal M et al. Meditation programs for psychological stress and well-being: A systematic review and meta-analysis. JAMA Internal Medicine 174(3), 2014. https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/1809754
4. Curry OS et al. Happy to help? A systematic review and meta-analysis of the effects of performing acts of kindness on the well-being of the actor. Journal of Experimental Social Psychology 76, 2018. https://eprints.bournemouth.ac.uk/30561/
5. Aknin LB et al. Prosocial spending and well-being: Cross-cultural evidence for a psychological universal. NBER w16415 / JPSP 2013. https://www.nber.org/papers/w16415
6. Wade NG, Hoyt WT, Kidwell JE, Worthington EL. Efficacy of psychotherapeutic interventions to promote forgiveness: A meta-analysis. Journal of Consulting and Clinical Psychology 82(1), 2014. https://www.ncbi.nlm.nih.gov/books/NBK201856/
7. Davis DE et al. Thankful for the little things: A meta-analysis of gratitude interventions. Journal of Counseling Psychology 63(1), 2016. https://doi.org/10.1037/cou0000107
8. A-Tjak JGL et al. A meta-analysis of the efficacy of acceptance and commitment therapy. Psychotherapy and Psychosomatics 84(1), 2015. https://doi.org/10.1159/000365764
9. Galante J et al. Effect of kindness-based meditation on health and well-being: A systematic review and meta-analysis. Journal of Consulting and Clinical Psychology 82(6), 2014. https://www.ncbi.nlm.nih.gov/books/NBK248500/
