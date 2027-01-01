# Search for the lines that start with 'X' followed by any non
# WHitespac char and ':'
# Follwed by a space and any number.
# The number can include a decimal

# .* we are saying followed by zero or more char



import re 

hand = open('mbox-short.txt')

for line in hand:
    line = line.rstrip()
# We are saying - we want lines that start with X-
# Follwed by zero or more char( .*)
# Colon (:) coming after and then a space
# Then after the space we are looking for one or more char that are either digit ([0-9]) or a decimal point (.)
# and we are using the + to indicate one or more of those char.
    if re.search(r'^X-.*: [0-9.]+', line):
        print(line)

