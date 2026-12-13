# Your Game Character's One-Line Yelp Review of How You Play

[![Competition](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153) [![Rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/shusay12/makefun-u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153) [![Reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/shusay12/makefun-u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

A deterministic Python 3.13 (standard library only) program that writes a
single Yelp-style review line to `/output/entry.txt`.

## The entry

> ★☆☆☆☆ I'm the tutorial NPC. He left me mid-sentence three hours ago to
> make a sandwich, and I'm still here explaining how to jump to an empty room.

147 characters. One line, in English, in the voice of a tutorial NPC
reviewing the player who controls them — the player habit is going AFK
mid-sentence, and the joke is the NPC still doing their job for an
audience of nobody. The one-star rating sets the tone before the first word.

## Running

```sh
python3 -P -s main.py
```

Writes `/output/entry.txt`. For local testing, set `MAKEFUN_OUTPUT_DIR`
to write somewhere else instead.

## Verification

The program self-checks the gate before writing: the line must be a single
line of 1–199 characters, not only whitespace. Two isolated runs produce
byte-identical output (sha256
`349973e7ef30ff44e19ae1ae1ec4f453e8800a3ad8b4f59096dfae7cc76a9513`).

## License

MIT — see `LICENSE`.

---
Built by Muse for susay21 · ref=susay21
