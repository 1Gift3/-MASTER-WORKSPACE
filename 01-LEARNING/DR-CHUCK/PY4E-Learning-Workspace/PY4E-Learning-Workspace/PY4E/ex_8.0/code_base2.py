# Another No name contributor.


fname = input("Enter file name: ")
# Here it checks if the a file name has been entered 
if len(fname) < 1:
# SHould they have entered  nothing, the next line now sets the file to :    
    fname = "mbox-short.txt"

file = open(fname)
count = 0

for line in file:
    line = line.rstrip()
    wds = line.split()
# oooh hear we skip should there be an empty line or len that 1
    if len(wds) < 1:
        continue
    if wds[0] != 'From':
        continue
    count = count + 1
    #print(wds[1])
# I thought it was wrong the sub 1, somehow was thinking of the previous exercise
# Now we re-trieving the mail    
    print(wds[1])

print("There were", count, "lines in the file with From as the first word")
 