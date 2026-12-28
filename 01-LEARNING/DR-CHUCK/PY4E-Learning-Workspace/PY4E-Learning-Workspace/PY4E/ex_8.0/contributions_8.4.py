# John Koles code


inp = input("Enter File Name: ")

fhand = open(inp,'r')

vocablist = list()

for line in fhand:

    words = line.split()

    for word in words:
# With Line 16 here can achieved in two ways
# We can have 'if word not in' or use it but wont be needing a continue as it will skip words 
        if word in vocablist: continue

        vocablist.append(word)

    vocablist.sort()

print(vocablist)