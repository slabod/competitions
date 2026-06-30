n, a, b = list(map(int, input().split()))

print(round(a + (b-a)*n/(n+1), 3))
