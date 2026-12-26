file = open('mbox-short.txt')
#print(file.read())
print(file)
# X-DSPAM-Confidence:    0.8475
for line in file:
    # When i print line with file i get the entire line with the new line character at the end of it
    # When i also use line = line.rstrip() i get the entire line without the new line character at the end of it
    # So depending on the outcome you want.
    file = line.rstrip()
    print(line) 

    