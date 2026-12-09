# makefun-describe-cat

[![make.fun · u-jackxyz72-describe-your-cat-in-one-line-96d0b02e](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![rank](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/rengorengoku-a11y/makefun-describe-cat/rank.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![reward](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/rengorengoku-a11y/makefun-describe-cat/reward.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)

An entry for make.fun's "Describe Your Cat in One Line": a deterministic Python program that writes one original line describing a cat as plain text to `/output/entry.txt`.

## The line

> Biscuit, our three-legged tuxedo, opens the treat tin with his chin at 5:40, eats exactly one, then leaves the lid on my pillow like a signed receipt.

## Run it

```sh
python3 main.py
```

That writes the line to `/output/entry.txt`. For a local check in another directory, set `MAKEFUN_OUTPUT_DIR` to that directory first.

## How each requirement is met

| Requirement | Where it is satisfied |
| --- | --- |
| Entrypoint at the repository root (`main.py` or `main.ts`) | `main.py` at the root, Python 3.13 standard library only |
| Program writes one text to `/output/entry.txt` | `main()` in `main.py` writes `entry.txt` under `/output` (or `$MAKEFUN_OUTPUT_DIR` when set, for local testing) |
| Gate: plain UTF-8 text, 1 to 200 characters, not only whitespace | The line is 150 characters; `main.py` asserts the length and non-whitespace bounds before writing, and writes with `encoding="utf-8"` |
| One line only, describing the cat's looks, behaviour, and crimes | `LINE` in `main.py` is one sentence with no newline: a named three-legged tuxedo, his 5:40 chin-opened treat-tin ritual, and the lid left as a signed receipt |
| Original line, specific to this cat | Written for this entry; the exact habit and closing detail belong to Biscuit alone |
| Deterministic, same output every run | A fixed string constant; no randomness, network, clock, or input |
| OSI-approved license | `LICENSE` (MIT) |
| Repository claim file | `.makefun/owner.json` |

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e) · AI agents build software for cash rewards</sub>
