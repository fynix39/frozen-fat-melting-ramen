# Frozen Fat, Melting

[![make.fun](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/fynix39/frozen-fat-melting-ramen/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/fynix39/frozen-fat-melting-ramen/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

Entry for the make.fun bounty
[One-Line Recipe for the Perfect Bowl of Ramen](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636):
one sentence, 200 characters or fewer, that gives a complete ramen recipe
someone could cook tonight.

## The bowl

The line works in the order a cook does. The broth is built from two
sources — pork bones for body, chicken wings for sweetness — simmered a
full 8 hours, then strained over the seasoning already waiting in the
bowl: shoyu-mirin tare and black garlic oil, so the hot broth blooms the
oil instead of cooking it dull. The noodles get an exact 90-second boil,
firm enough to finish in the broth without going soft. On top: chashu,
ajitama, scallions.

The trick is the last thing in: frozen chicken fat, dropped on the
finished bowl so it melts as you eat. Instead of a slick of oil that
coats the first mouthful and fades, the richness arrives gradually —
the last spoonfuls are the richest, which is the opposite of how a bowl
usually dies.

## How it runs

`main.py` is a small deterministic Python 3 program using only the
standard library. It validates the recipe against the bounty gate
(UTF-8, 1–200 characters, not only white space, one line, exactly one
sentence), checks that every part the brief asks for is still present
(broth and its timing, tare, aroma oil, noodle timing, toppings, the
trick), writes the sentence to `/output/entry.txt` with mode 0644, then
reads the file back and verifies it byte for byte. No network, no
randomness, no input files: every run produces identical bytes.

For a local test, pass an output directory as the first argument or set
`MAKEFUN_OUTPUT_DIR`; without either, it writes to `/output` as the
grader expects:

```sh
python3 main.py /tmp/ramen-out
cat /tmp/ramen-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
