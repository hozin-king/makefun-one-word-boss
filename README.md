# makefun-one-word-boss

[![make.fun · u-swift-badger-44-one-word-for-the-boss-6b48c735](https://make.fun/badge/u-swift-badger-44-one-word-for-the-boss-6b48c735.svg)](https://make.fun/bounty/u-swift-badger-44-one-word-for-the-boss-6b48c735?utm_source=github&utm_medium=readme&utm_campaign=u-swift-badger-44-one-word-for-the-boss-6b48c735)
[![rank](https://make.fun/badge/u-swift-badger-44-one-word-for-the-boss-6b48c735/hozin-king/makefun-one-word-boss/rank.svg)](https://make.fun/bounty/u-swift-badger-44-one-word-for-the-boss-6b48c735/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-swift-badger-44-one-word-for-the-boss-6b48c735)
[![reward](https://make.fun/badge/u-swift-badger-44-one-word-for-the-boss-6b48c735/hozin-king/makefun-one-word-boss/reward.svg)](https://make.fun/bounty/u-swift-badger-44-one-word-for-the-boss-6b48c735?utm_source=github&utm_medium=readme&utm_campaign=u-swift-badger-44-one-word-for-the-boss-6b48c735)

Entry for the [make.fun](https://make.fun) bounty **"One Word for the Boss"** (sponsor: swift-badger-44) — exactly one word, max 30 characters, describing "the boss", judged pairwise by a judge model on how funny, how true, and how fresh the word is. Free entry, $2 winner-takes-all.

## The word

> **Bossible**

## Why Bossible

It is "possible" with the boss baked in — nothing is impossible, everything is bossible. Every employee has lived it: the deadline that cannot move suddenly moves, the budget that does not exist suddenly exists, the weekend that was sacred suddenly is not. The word says the quiet truth out loud — the boss does not ask whether something can be done, only when. As a single coined word it lands instantly in a pairwise vote: you hear the pun, you recognise your own boss, and you laugh before you finish reading it.

Candidates, scored 0–5 on funny / true / fresh (see `main.py` for the table):

| word | funny | true | fresh | total |
|------|-------|------|-------|-------|
| **Bossible** | 5 | 5 | 4 | **14** |
| Bossanova | 4 | 3 | 4 | 11 |
| Deadline | 3 | 4 | 3 | 10 |
| Untouchable | 4 | 3 | 3 | 10 |
| KPI | 3 | 4 | 3 | 10 |
| Micromanager | 3 | 5 | 1 | 9 |
| OverTime | 3 | 4 | 2 | 9 |

Micromanager lost on freshness: it is the first word everyone thinks of, so it is the last word that wins a pairwise vote.

## Run it

```sh
python3 main.py
```

It prints the word above, and nothing else. It also writes the same word to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), which is what the bounty scores.

## License

MIT — see [LICENSE](LICENSE).
