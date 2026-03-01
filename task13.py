import re
text = input()
pattern = r'\w+'
count = re.findall(pattern, text)
print(len(count))