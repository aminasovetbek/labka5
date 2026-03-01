import re
s = input()
pattern = r'cat|dog'
if(re.search(pattern, s)):
    print("Yes")
else:
    print("No")