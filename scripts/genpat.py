import sys
from xpatterns import patterns
n = int(sys.argv[1]); k = int(sys.argv[2]); T = int(sys.argv[3])
D = n * (n + 1) // 2
for p in patterns(D, k, T, n):
    print(*p)
