# John Koles code


inp = input("Enter File Name: ")

fhand = open(inp,'r')

vocablist = list()

for line in fhand:

    words = line.split()

    for word in words:

            if word not in vocablist:

                vocablist.append(word)

    vocablist.sort()

print(vocablist)