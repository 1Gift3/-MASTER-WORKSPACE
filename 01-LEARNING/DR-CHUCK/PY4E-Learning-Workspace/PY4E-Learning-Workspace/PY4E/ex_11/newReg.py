# Search for lines that have an at sign between characters
# The characters must  be a letter or number.

import re 

hand= open('mbox-short.txt')

for line in hand:
    line = line.rstrip()

# Interesting on this one 
# Firstly we are looking for substrings that start with a single lowecase letter, uppercase letter, or number "[a-zA-Z0-9]"    
# Followed by zero or more non blank char "\S*"
# This is followed by an @ sign
# Then all is followed by an uppercase or lowercase letter "[a-zA-Z]" 
# But NOTE we switched from + to * to indicate zero or more non blank characters since [a-zA-Z0-9] only matches a single character and we want to match more than one character before the @ sign.

# Note again that * or + applies to the single char immediately to the left of the plus or asterisk
    x = re.findall(r'[a-zA-Z0-9]\S*@\S*[a-zA-Z]', line)

    if len(x) > 0:
        print(x)