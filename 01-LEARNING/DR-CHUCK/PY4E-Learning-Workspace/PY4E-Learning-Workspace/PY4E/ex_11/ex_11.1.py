# So from Here i think things are abit Different.

# Data Visualisations expression statements and the rest dont need me to write here. 

 # Searching for lins that start with 'F', followed by
 # 2 characters, follwed by 'm:'

# Thats how use regular expressions importing
import re 
hand = open('mbox-short.txt')

for line in hand:
    line = line.rstrip()
# We've used special character . punto or full stop to match any character. So we are looking for lines that start with F, followed by any two characters, followed by m:    
# This ^ matches the beginning of the line.
    if re.search('^F..m:', line):
        print(line)

