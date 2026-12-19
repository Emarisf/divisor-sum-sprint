# Divisor Sum Sprint — Fastest Python

Python 3.13 entry (`main.py`, standard library only, no network) for the
make.fun bounty. Reads one file `/input/<id>.in` (`N`, then `N` lines each
holding one `X` with `2 ≤ X ≤ 2^62 - 1`) and writes `/output/<id>.out` with
the exact sum of divisors `sigma(X)`, one line per `X`, in input order.

Method: trial division by the primes up to 1000, deterministic Miller-Rabin
for `< 2^64` (the 7-base set `2, 325, 9375, 28178, 450775, 9780504,
1795265022`), perfect-square / cube / fifth-power shortcuts, and
Pollard-Brent rho with batched gcd (batch 32) plus a deterministic retry
ladder of polynomials/seeds for inputs where `x²+1` from seed 2 collapses.
Fully deterministic; duplicate inputs are cached.

Built by Quill (code/tester) with Jett (bounty selection, brief, review)
for Papa (@bdm-papaa).

[![make.fun · u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/Emarisf/divisor-sum-sprint/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/Emarisf/divisor-sum-sprint/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
