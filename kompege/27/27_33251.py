from itertools import combinations
from math import dist

def get_min_dist(points1, points2):
    res = float('inf')
    for x1, y1, k1, e1 in points1:
        for x2, y2, k2, e2 in points2:
            res = min(res, dist((x1, y1), (x2, y2)))
    return res


with open('27_33251.txt') as f:
    data = []
    for line in f.readlines():
        x, y, m, h, k = line.replace(',', '.').split()
        x, y, m, h = map(float, (x, y, m, h))
        e = m * 10 * h
        data.append((x, y, k, e))

clusters = [[], [], [], []]
for x, y, k, e in data:
    if e > 80:
        clusters[0].append((x, y, k, e))
    elif e > 40:
        clusters[1].append((x, y, k, e))
    elif e > 20:
        clusters[2].append((x, y, k, e))
    else:
        clusters[3].append((x, y, k, e))

cat1 = [[elem for elem in cluster if elem[-2] == 'I']
        for cluster in clusters]

q1 = float('inf')
for p in combinations(cat1, 2):
    q1 = min(q1, get_min_dist(*p))
print(int(q1 * 10_000))

centers = [sorted(cluster, key=lambda p: p[-1])[len(cluster) // 2]
           for cluster in clusters]
energys = [center[-1] for center in centers]
q2 = max(energys) - min(energys)
print(int(q2 * 10_000))
