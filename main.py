import glob; line, = glob.glob('/input/*')
y = open(line)
next(y); line = open(line.replace('in', 'out'), 'w')
for one in y:
 x, i = map(int, one.split()); i += 1; rows = list(y.read(x * i) + '#' * i); node, s = map(rows.index, 'ES'); s = [(s, 0)]
 for j, start in s:
  for nxt in j - i, j + i, j - 1, j + 1:
   if rows[nxt] > '#': rows[nxt] = '#'; s.append((nxt, start + 1))
 print(dict(s).get(node, -1), file = line)
