# Hesham Katr - 2 months ago
# the below is the solution however number of highest occurancies of email is 10 not 5 as stated in py playground

# My comments
#


name = input("Enter file:")

if len(name) < 1:
    name = "mbox-short.txt"

counts= dict()
handle = open(name)
# Eish it hhit again , i did the mistak i wasnt able to see on the previous codebase now again 
# - the "From" "from"
for line in handle:
    if not line.startswith("From ") : continue
    words=line.split()
# So i believe here the get is saying get the 2nd word (email) and assign a default should there be no value
# counts retrieves the mail current count 
# words[1] is the mail
# Then the counts[words[1]] stores the count back in the dict

    counts[words[1]]=counts.get(words[1],0)+1

bigcount = None
bigword = None

for word,count in counts.items():
    if bigcount is None or count > bigcount:
        bigword = word
        bigcount = count

print(bigword, bigcount)