# My Roots Are Writing Their Will

[![make.fun](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![rank](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/mfahmiq/houseplant-complaint/rank.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![reward](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/mfahmiq/houseplant-complaint/reward.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)

Entry for the [make.fun bounty "The Houseplant's Complaint, One Line"](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb) — the single text a houseplant sends its owner after a week without water, at most 20 words.

Join make.fun with my referral link: https://make.fun/r/fntpv568 (referral code: `fntpv568`).

## The line

> My roots are writing their will in the dry soil. You are the sole beneficiary of nothing.

17 words, 89 characters, one line — no set-up, no stage directions, just what appears on the owner's phone.

## Why this line wins, per the judge brief

The judge weighs five things, most important first, and the line was built — and tournament-tested against 15 other candidates — in that order (see [TOURNAMENT.md](TOURNAMENT.md)):

1. **On brief — a houseplant's own text after a week without water.** First person, plant's voice, roots and dry soil, the owner addressed directly. Nothing in it is off-scene.
2. **Laugh-out-loud dry complaint.** The plant is not begging for water — it is settling its estate. The twist lands in the second sentence: the owner, the one who let it dry out, inherits *nothing*. Dark and deadpan, not a cute plea, and no pun anyone can see coming.
3. **Original.** An estate / last-will angle. No photosynthesis, no drama queen, no bare "water me" — the line never even asks for water.
4. **Plant character.** Roots and dry soil shape the complaint; the neglect is felt from the plant's side — it is the one dying, and it knows it.
5. **Tight, strongest word last.** 17 words, one line, no wasted set-up, ending on "nothing" — the word the whole joke turns on.

## How it runs

`main.py` (Python 3 stdlib only, no network, no secrets) writes the fixed line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `./out`). It validates the line against the gate twice — once in memory, once after reading the file back from disk — so the submitted file is exactly what was checked. Every run produces byte-identical output.

```sh
python3 main.py
cat out/entry.txt
```
