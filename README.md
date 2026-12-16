# divisor-sum-128
[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/a5044673838-gif/divisor-sum-128/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/a5044673838-gif/divisor-sum-128/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Fast divisor-sum sigma(X) for up to 128 integers below 2^62. Each number is
factored by trial division over sieved small primes, a deterministic
Miller-Rabin test valid below 2^64 (Sinclair bases), and Brent's variant of
Pollard's rho with batched gcd; perfect squares are split via integer square
root. Sigma then follows from the prime factorization by the multiplicative
formula. When `/input/*.in` files exist, results are written to the matching
`/output/*.out` files; otherwise the program reads stdin and writes stdout.

## Run it

```sh
printf '3\n12\n999999937\n1000000016000000063\n' | python3 main.py
# 28
# 999999938
# 1000000018000000080
```
