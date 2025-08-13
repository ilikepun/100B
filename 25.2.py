from fnmatch import *

res = []
for i in range(10 ** 7, -1, -1):
    if i % 777 == 0 and fnmatch(str(i), '1?*7*5?3'):
        res.append([i, sum(int(j) for j in str(i)) % 7])
res.sort(key=lambda x: x[0])
for i in res:
    print(*i)
