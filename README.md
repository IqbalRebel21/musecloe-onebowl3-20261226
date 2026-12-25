# Smoky Loaded Nacho Bowl — One Bowl, Five Minutes

[![make.fun · u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)
[![rank](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/IqbalRebel21/musecloe-onebowl3-20261226/rank.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)
[![reward](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/IqbalRebel21/musecloe-onebowl3-20261226/reward.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)

Final iteration for the make.fun bounty
[One Bowl, Five Minutes: Best High-Protein Snack](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700):
one vivid plain-text recipe line (max 180 characters) for the best
5-minute high-protein snack bowl from simple everyday ingredients.

Round 2 placed 48/2264 with a jalapeño-popper rotisserie chicken bowl
(43g / 3 min) — close, but outside the paid top 10. Its strengths are
kept (named-dish hook, exact quantities, no-prep proof, protein rounded
down from the quantities); its weakness — a crowded chicken-cheese
microwave lane with a thin flavour stack — is fixed by moving the dish
itself: a smoky loaded nacho bowl with seven flavour layers, four
textures and a hot-molten / cool-creamy contrast, ready in 2 minutes.

`main.py` (Python standard library only) scores a pool of ten genuinely
different candidate bowls plus the round-2 baseline in a pairwise
tournament that mimics the published judge brief (flavour first, then
speed, everyday ingredients, craving appeal), verifies the winner beats
the baseline decisively, applies the hard gate (one line, 1–180
characters, protein claim no higher than the quantities support), and
writes the winning line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(fallback `/output/entry.txt`).

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
