import os, sys
from math import gcd, isqrt

P = []  # primes < 1000
s = [True] * 1000
for i in range(2, 1000):
  if s[i]:
    P.append(i)
    for j in range(i * i, 1000, i):
      s[j] = False


def is_prime(n):
  if n < 2: return False
  if n % 2 == 0: return n == 2
  d = n - 1
  s = (d & -d).bit_length() - 1
  d >>= s
  for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):  # Sinclair bases
    a %= n
    if a == 0: continue
    x = pow(a, d, n)
    if x == 1 or x == n - 1: continue
    for _ in range(s - 1):
      x = x * x % n
      if x == n - 1:
        break
    else:
      return False
  return True


def rho(n):
  # Pollard-Brent rho; retry with next c if it fails.
  c = 1
  while True:
    y, r, q, g = 2, 1, 1, 1
    while g == 1:
      x = y
      for _ in range(r):
        y = (y * y + c) % n
      k = 0
      while k < r and g == 1:
        ys = y
        for _ in range(min(128, r - k)):
          y = (y * y + c) % n
          q = q * abs(x - y) % n
        g = gcd(q, n)
        k += 128
      r *= 2
    if g < n:
      return g
    g = 1  # g == n: replay the last block step by step
    while g == 1:
      ys = (ys * ys + c) % n
      g = gcd(abs(x - ys), n)
    if g < n:
      return g
    c += 1


def factor(n, d):
  if n == 1: return
  r = isqrt(n)
  if r * r == n:
    sub = {}
    factor(r, sub)
    for p, e in sub.items():
      d[p] = d.get(p, 0) + 2 * e
    return
  if is_prime(n):
    d[n] = d.get(n, 0) + 1
    return
  g = rho(n)
  factor(g, d)
  factor(n // g, d)



cache = {}


def sigma(n):
  if n in cache: return cache[n]
  m, d = n, {}
  for p in P:
    if p * p > m: break
    while m % p == 0:
      d[p] = d.get(p, 0) + 1
      m //= p
  if m > 1: factor(m, d)
  ans = 1
  for p, e in d.items():
    ans *= (p ** (e + 1) - 1) // (p - 1)
  cache[n] = ans
  return ans


def solve(text):
  nums = list(map(int, text.split()))
  if not nums: return ""
  return "".join(str(sigma(x)) + "\n" for x in nums[1:1 + nums[0]])



def main():
  inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
  out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
  names = sorted(f for f in os.listdir(inp) if f.endswith(".in")) \
    if os.path.isdir(inp) else []
  if not names:
    sys.stdout.write(solve(sys.stdin.read()))
    return
  os.makedirs(out, exist_ok=True)
  for name in names:
    with open(os.path.join(inp, name)) as f:
      text = f.read()
    with open(os.path.join(out, name[:-3] + ".out"), "w") as f:
      f.write(solve(text))



if __name__ == "__main__":
  main()
