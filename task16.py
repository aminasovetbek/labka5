import re
input_text = input()
pattern = r"Name:\s+(.+),\s+Age:\s+(.+)"

match = re.search(pattern, input_text)

if match:
    name = match.group(1)
    age = match.group(2)
    print(f"{name} {age}")