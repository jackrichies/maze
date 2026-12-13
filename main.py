

import math
import os
import re
import sys
from collections import Counter, defaultdict, deque
for file in os.scandir('/input'):
    out = open(file.path.replace('in', 'out'), 'w')
    line = open(file.path).read()
    for rows in re.split(r' \d+\n', line)[1:]:
        total = rows.index('\n') + 1
        rows += '\n' * total
        value, start = map(rows.index, 'SE')
        dist = [-1] * len(rows)
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node - 1, node - total, node + total, node + 1:
                if rows[nxt]>'#'and dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[value], file=out)