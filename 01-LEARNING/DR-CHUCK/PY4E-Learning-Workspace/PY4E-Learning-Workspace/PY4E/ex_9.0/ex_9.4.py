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

# Using the build in method get
# The method "get" takes a key and a default value
# If the key of email is in t here get back the value under the key, otherwise return a default of Zero
# I tried changing th e counts[email] to something else which i got dff results
#  - so what i understand about this is that its the count associated with the current key
#  - which uodates  the count but not renaming the email key
# We store all the count in the dictionary counts[email]
    counts[email] = counts.get(email,0) + 1

bigcount = None
bigname = None

# Here we are looping thru the dictionary 
for name,count in counts.items():
        if bigname is None or count > bigcount:
            bigname = name
            bigcount = count
        
print(bigname, bigcount)

