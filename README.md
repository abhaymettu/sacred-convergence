The paper lives at https://www.abhaymettu.com/research/sacred-convergence/ - this repo holds the data, code, and every intermediate artifact behind it.

# sacred-convergence

What do the major religious texts independently agree on? We extracted every advice-shaped passage from 122,230 verses across nine public corpora (Bible, Tanakh, Quran, Bhagavad Gita, Dhammapada, Tao Te Ching, Guru Granth Sahib, plus Marcus Aurelius and Epictetus as a secular Stoic control), clustered them into 50 advice themes, and found nine that appear in every religious tradition - each mapped to the psychology literature with verified effect sizes.

**Read the paper: [paper/PAPER.md](paper/PAPER.md)**

![convergence matrix](figures/convergence_matrix.png)

## Layout

- `paper/PAPER.md` - the writeup (abstract, data, methods, results, limitations, references)
- `figures/` - the convergence matrix (PNG + SVG)
- `analysis/` - theme statistics and the theme-to-psychology map (JSON)
- `scripts/` - normalize.py, prefilter.py, analyze.py, make_figure.py
- `data/` - every intermediate artifact: normalized units, pre-filter candidates, LLM extraction and classification outputs, themes
- `SOURCES.md` - download URLs and license status for every corpus

## Headline

Nine advice themes appear in all seven religious traditions: control anger, master desire, stay vigilant, show kindness, give generously, be humble, seek wisdom, practice moderation, do not kill. The secular Stoic control independently produced eight of the nine. Where psychology has run the experiments, the converged advice works (anger d = 0.70, self-control d = 0.62, mindfulness d = 0.38, kindness delta = 0.28, forgiveness delta = 0.56).
