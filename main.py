


import math
import os
import re
import sys
from collections import Counter, defaultdict, deque
from dataclasses import dataclass, field
for row in os.scandir('/input'):
    options = open(row.path.replace('in', 'out'), 'w')
    line = open(row.path).read()
    for rows in re.split(r' \d+\n', line)[1:]:
        values = rows.index('\n') + 1
        int, start = map(rows.index, 'SE')
        rows += '\n' * values
        dist = [-1] * len(rows)
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node - values, node + values, node + 1, node-1:
                if rows[nxt]>'#'and dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[int], file=options)