"""Killer chart: convergence matrix. themes (rows) x corpora (cols), dot area ~ count,
right rail = psychology effect size. Colorblind-safe (Okabe-Ito)."""
import json, math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

stats = json.load(open('analysis/theme_stats.json'))
pmap = json.load(open('analysis/psych_map.json'))
EVIDENCE_ORDER = ['control-your-anger','master-desire-and-the-senses','stay-vigilant-and-diligent',
 'show-kindness-to-all-beings','give-generously-to-the-needy','cultivate-humility',
 'seek-wisdom-and-instruction','practice-moderation-in-appetites','do-not-kill-unlawfully']
NEAR_ORDER = ['forgive-and-show-mercy','accept-what-you-cannot-control','subdue-ego-and-self-will',
 'speak-truthfully','cultivate-contentment','treat-others-as-yourself',
 'be-courageous-and-unafraid','restrain-your-speech']
byid = {t['theme_id']: t for t in stats['themes']}
univ = [byid[i] for i in EVIDENCE_ORDER if i in byid and byid[i]['n_religions']==7]
near = [byid[i] for i in NEAR_ORDER if i in byid and byid[i]['n_religions']==6]
themes = univ + near
adv = stats['per_tradition']['advice']
COLS = ['christianity','judaism','islam','hinduism','buddhism','taoism','sikhism','stoic_control']
COL_LABELS = ['Bible','Tanakh','Quran','Gita','Dham-\nmapada','Tao Te\nChing','Guru Granth\nSahib','Stoics\n(control)']
FILL = '#0072B2'; CONTROL_FILL = '#009E73'  # Okabe-Ito blue / bluish green

fig, ax = plt.subplots(figsize=(13.4, 0.55 * len(themes) + 2.4))
maxsh = max(t['coverage'].get(c,0)/adv[c] for t in themes for c in COLS) or 1
for yi, t in enumerate(themes):
    for xi, c in enumerate(COLS):
        n = t['coverage'].get(c, 0)
        sh = n / adv[c]
        if n > 0:
            s = 60 + 1100 * math.sqrt(sh / maxsh)
            ax.scatter(xi, -yi, s=s, c=FILL if c != 'stoic_control' else CONTROL_FILL,
                       alpha=0.85, edgecolors='none', zorder=3)
        else:
            ax.scatter(xi, -yi, s=26, facecolors='none', edgecolors='#BBBBBB', linewidths=1.2, zorder=3)
    # right rail: psych effect
    pm = pmap.get(t['theme_id'])
    if pm and pm.get('effect'):
        ax.text(len(COLS) + 0.35, -yi, f"{pm['effect']}", va='center', fontsize=9, family='monospace')
    elif t['in_all_religions']:
        ax.text(len(COLS) + 0.35, -yi, "no settled effect", va='center', fontsize=8, color='#888888')
ax.set_xticks(range(len(COLS)))
ax.set_xticklabels(COL_LABELS, fontsize=9.5)
ax.set_yticks([-i for i in range(len(themes))])
labels = [t['name'] for t in themes]
ax.set_yticklabels(labels, fontsize=11)
ax.axhline(-len(univ) + 0.5, color='#CCCCCC', lw=1, ls='--')
ax.text(-0.65, 0.9, 'in all 7 religions', fontsize=9, fontweight='bold')
ax.text(-0.65, -len(univ) + 0.15, 'in 6 of 7', fontsize=9, fontweight='bold')
ax.text(len(COLS) + 0.35, 0.8, "psych evidence\n(meta-analytic)", fontsize=9, style='italic')
ax.set_xlim(-0.7, len(COLS) + 3.1)
ax.set_ylim(-len(themes) - 0.6, 1.6)
for s in ['top','right','left','bottom']: ax.spines[s].set_visible(False)
ax.tick_params(length=0)
ax.grid(axis='x', color='#EEEEEE', zorder=0)
plt.subplots_adjust(left=0.24, right=0.86, top=0.9, bottom=0.09)
ax.set_title('What the texts agree on: advice themes by tradition (dot size = share of that tradition\'s advice passages)', fontsize=11, loc='left')
plt.savefig('figures/convergence_matrix.png', dpi=200)
plt.savefig('figures/convergence_matrix.svg')
print("figure written:", len(themes), "universal themes")
