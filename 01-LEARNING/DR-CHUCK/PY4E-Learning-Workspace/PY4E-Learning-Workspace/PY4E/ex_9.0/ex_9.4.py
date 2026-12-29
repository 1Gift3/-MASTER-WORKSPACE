fh = open('mbox-short.txt')
counts = dict()
# How am i spltting a file without for loop?
# It said object has no attribute
#emails = fh.split()        


for word in fh:
    emails = word.split()
    if len(emails) < 2 : continue
    if emails[0] != "From": continue 
    
    #emails = fh.split()
    #print(emails[2])

    email = emails[1]
    counts[email] = counts.get(email,0) + 1

bigcount = None
bigname = None

for name,count in counts.items():
    if bigname is None or count > bigcount:
        bigname = name
        bigcount = count
    print(bigname, bigcount)

