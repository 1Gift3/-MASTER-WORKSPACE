#We are searching for lines that start with From and have an @ sign.

import re

hand = open('mbox-short.txt')

for line in hand:
    line = line.rstrip()
# The search string here will match lines that start with From: and have one or more characters followed by an @ sign. 
# The .+ means one or more characters of any kind  
    if re.search('^From:.+@', line):
        print(line)

