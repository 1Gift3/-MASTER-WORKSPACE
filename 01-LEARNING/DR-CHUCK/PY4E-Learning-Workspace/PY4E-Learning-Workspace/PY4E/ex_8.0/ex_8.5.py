fh = open('mbox-short.txt')
count = 0
emails = fh.split()        


for word in fh:
    if len(emails) < 2 : continue
    if emails[0] != "from": continue 

    print(emails[2])
    count = count + 1

print( "There were", count, "Line in the file with From as the frst word")
