import re
s = input()
p = input()
r = input()
rep = re.sub(p, r, s)
print(rep)