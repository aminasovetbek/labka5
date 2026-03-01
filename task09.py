s = input()
words = s.split()
count = 0
for i in words:
    if(len(i) == 3):
        count+= 1
print(count)