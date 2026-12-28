#No name contributor


# Yeeesh this is very interesting
# Using a Function - word_extraction.
# Function return s code that was computed
def word_extraction_fromLinesOfTextFile():
    #fname = input("Enter file name: ")
    #if len(fname) < 1:
    fh = open("mbox-short.txt")

    #fh = open(fname)
    count = 0
    counts = list()
    for line in fh:
        line = line.rstrip()
        if not line.startswith("From "):
            continue
#  Here since it was checked thay if not line, what comes here from is only those that begin with From
        lines = line.split()
        lst = lines[1]
        counts.append(lst)
# A short cut of count + 1 , the in-place operator.
        count += 1
        # print(line)
    for wrd in counts:
        print(wrd)
    print("There were", count, "lines in the file with From as the first word")
    
word_extraction_fromLinesOfTextFile()