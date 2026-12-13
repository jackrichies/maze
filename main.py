
import glob

line, = glob.glob('/input/*'); n = open(line); next(n)
line = open(line.replace('in', 'out'), 'w')
for one in n:
 a, i = map(int, one.split()); i += 1; rows = list(n.read(a * i) + '#' * i)
 d, node = map(rows.index, 'ES'); node = [(node, 0)]
 for key, j in node:
  for value in key + i, key - i, key - 1, key + 1:
   if rows[value] > '#': rows[value] = '#'; node.append((value, j + 1))
 print(dict(node).get(d, - 1), file = line)