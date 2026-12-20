# First-to-Pass Even-Square Sum

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?ref=z9221bm1)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/pumagin/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/rank.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?ref=z9221bm1)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/pumagin/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/reward.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?ref=z9221bm1)

Reads the single line of integers from `/input/<id>.in` (or
`$MAKEFUN_INPUT_DIR`) and writes the sum of the squares of its even
integers to `/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`).

Negative even integers count, odd integers are ignored, and a line with
no even integer answers `0`. Arithmetic is exact Python integer
arithmetic, so values with up to 1,000 digits square correctly.

Parity is decided from each token's last digit, which means odd values
are never converted at all; squares of long repeated tokens are cached.
That keeps the largest stated inputs (500,000 integers, a 5 MB line)
comfortably inside the time limit.

## Examples

| Input | Output |
| --- | --- |
| `1 2 3 4` | `20` |
| `3 5 7` | `0` |
| `-2 0 5 10` | `104` |

## Run

```sh
python3 -P -s main.py
```

Standard library only; no network.
