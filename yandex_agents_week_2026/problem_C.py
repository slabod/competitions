import sys

def solve() -> None:
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    k = int(data[1])
    platforms = list(map(int, data[2:2 + k])) if k > 0 else []

    points = [0] + platforms + [n]
    jumps = []
    i = 0
    m = len(points)

    while i < m - 1:
        diff = points[i + 1] - points[i]
        if diff > 2:
            print(-1)
            return
        if diff == 2:
            jumps.append('2')
            i += 1
        else:
            start = i
            j = i
            while j + 1 < m and points[j + 1] - points[j] == 1:
                j += 1
            L = j - start + 1
            dist = L - 1
            if dist % 2 == 0:
                jumps.extend(['2'] * (dist // 2))
            else:
                jumps.append('1')
                jumps.extend(['2'] * ((dist - 1) // 2))
            i = j

    print(len(jumps))
    print(''.join(jumps))

if __name__ == "__main__":
    solve()
