import re
text = input()
pattern = r'\d{2,}'
sequences = re.findall(pattern, text)
print(" ".join(sequences))