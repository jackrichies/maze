

import glob
from collections import Counter, defaultdict, deque
f, = glob.glob('/input/*')
file = open(f)
out = open(f.replace('in', 'out'), 'w')
next(file)
for line in file:
      d, total = [int(token) for token in line.split()]
      total += 1
      rows = file.read(d * total) + '#' * total
      value, start = map(rows.index, 'ES')
      dist = [-1] * len(rows)
      queue = deque([start])
      dist[start] = 0
      while queue:
            node = queue.popleft()
            for nxt in node - 1, node - total, node + total, node + 1:
                  if rows[nxt]>'#'and dist[nxt] == -1:
                        queue.append(nxt)
                        dist[nxt] = dist[node] + 1
      print(dist[value], file = out)