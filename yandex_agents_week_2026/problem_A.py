import sys

data = list(map(int, sys.stdin.buffer.read().split()))
# if not data:
#     return
it = iter(data)
n = next(it)
q = next(it)

a = [next(it) for _ in range(n)]

diff = [0] * (n + 2)
for _ in range(q):
    l = next(it)
    r = next(it)
    diff[l] += 1
    diff[r + 1] -= 1

cnt = [0] * n
cur = 0
for i in range(1, n + 1):
    cur += diff[i]
    cnt[i - 1] = cur

cnt.sort()
a.sort()

ans = 0
for i in range(n):
    ans += cnt[i] * a[i]

print(ans)
