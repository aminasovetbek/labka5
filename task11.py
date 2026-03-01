import re
text = input()
count = 0
pattern = r'[A-Z]'
match = re.findall(pattern, text)
print(len(match))