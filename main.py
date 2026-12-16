import os, sys
from math import gcd, isqrt, prod

# Small primes by sieve, for trial division.
_lim = 1000
_sieve = bytearray(b"\x01") * (_lim + 1)
_sieve[0:2] = b"\x00\x00"
for _i in range(2, isqrt(_lim) + 1):
    if _sieve[_i]:
        _sieve[_i * _i :: _i] = b"\x00" * ((_lim - _i * _i) // _i + 1)
PRIMES = [i for i in range(_lim + 1) if _sieve[i]]
PRIMORIAL = prod(PRIMES)  # one gcd tells whether any small factor exists

# Deterministic Miller-Rabin bases for n < 2^64 (Sinclair).
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n):
    """Brent's Pollard rho; n odd composite, no tiny factors."""
    y, c, m = 2, 1, 256
    while True:
        g = r = q = 1
        while g == 1:
            x = y
            for _ in range(r // 8):  # unrolled: inner loop is the hot path
                y = (y * y + c) % n; y = (y * y + c) % n
                y = (y * y + c) % n; y = (y * y + c) % n
                y = (y * y + c) % n; y = (y * y + c) % n
                y = (y * y + c) % n; y = (y * y + c) % n
            for _ in range(r % 8):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = m if r - k > m else r - k
                for _ in range(lim // 8):
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q *= x - y
                    y = (y * y + c) % n; q = q * (x - y) % n
                for _ in range(lim % 8):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1
        y = 2 + c


def factor(n, out):
    if n == 1:
        return
    if is_prime(n):
        out[n] = out.get(n, 0) + 1
        return
    r = isqrt(n)
    if r * r == n:
        sub = {}
        factor(r, sub)
        for p, e in sub.items():
            out[p] = out.get(p, 0) + 2 * e
        return
    d = pollard(n)
    factor(d, out)
    factor(n // d, out)


def sigma(x):
    fac = {}
    n = x
    g = gcd(n, PRIMORIAL)
    if g > 1:  # extract exactly the small primes dividing g, then stop
        for p in PRIMES:
            if g % p == 0:
                while n % p == 0:
                    fac[p] = fac.get(p, 0) + 1
                    n //= p
                g //= p
                if g == 1:
                    break
    if n > 1:
        factor(n, fac)
    total = 1
    for p, e in fac.items():
        total *= p + 1 if e == 1 else (p ** (e + 1) - 1) // (p - 1)
    return total


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    vals = nums[1 : 1 + nums[0]]
    return ("\n".join(str(sigma(v)) for v in vals) + "\n").encode()


def main():
    ins = []
    if os.path.isdir("/input"):
        ins = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
    if ins:
        os.makedirs("/output", exist_ok=True)
        for f in ins:
            with open("/input/" + f, "rb") as fh:
                out = solve(fh.read())
            with open("/output/" + f[:-3] + ".out", "wb") as fh:
                fh.write(out)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
