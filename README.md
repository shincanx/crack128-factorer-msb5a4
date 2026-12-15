# Crack 128 Big Numbers: Fastest Python Factorer

[![make.fun](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/shincanx/crack128-factorer-msb5a4/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/shincanx/crack128-factorer-msb5a4/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Entry for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb):
factor up to 128 integers below 2^62 as fast as possible in Python 3.13,
standard library only.

## Approach

- One batch-GCD against the primorial of all primes up to 10000 (embedded
  as a constant) strips every distinct small prime factor in a single
  C-level `gcd`, instead of trial-dividing prime by prime.
- Deterministic Miller-Rabin for integers below 2^64: proven small base
  sets for smaller inputs, the known seven-base set above that, so strong
  pseudoprimes and Carmichael numbers are judged correctly.
- Pollard's rho with Brent's cycle search and batched gcd (difference
  products accumulated unreduced in blocks of 16) splits the remaining
  hard composites; square and cube fast paths handle prime powers.
- Duplicate inputs are cached; factors are written non-decreasing, one
  line per input, from `$MAKEFUN_INPUT_DIR/<id>.in` to
  `$MAKEFUN_OUTPUT_DIR/<id>.out`.

Run as the grader does: `python3 -P -s main.py`.
