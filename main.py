
import math
import os
import re
import sys
from collections import Counter, defaultdict, deque
from dataclasses import dataclass, field
for row in os.scandir('/input'):
    sys.stdout = open(row.path.replace('in', 'out'), 'w')
    for rows in open(row.path).read().split(' ')[1:]:
        line = len(rows.split('\n')[1]) + 1
        start, int = map(rows.index, 'SE')
        rows += '\n' * line
        dist = [-1] * len(rows)
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node - 1, node - line, node + line, node + 1:
                if rows[nxt] in '.E' and dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[int])