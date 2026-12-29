#Alamzeb Khan

fname=input("Enter file name: ")

histogram=dict()

try:
    fhandle=open(fname)
except:
    print("This file does not exsist: ",fname)
    exit()

#now reading through the file
for line in fhandle:
    line=line.rstrip()
    #skip uninteresting lines
    if not line.startswith('From') or line.startswith('From:'):
        continue

# This split enables us to get true the domain
# I tried again to remove where it splits @ just to split line which give emails and their values as in how many are there    
    words=line.split()
    
    #guardian
    if len(words)<2:
        continue

# OOOh it splits and gives sub of 1 the Item the mail
    words=words[1].split()
# aggg i ddnt read the entire code was already searching what is a histogram etc lol
    if words[0] not in histogram:
# Should an email first time appear add it with a count        
        histogram[words[0]]=1
    else:
# SHould it now appear again, add it to existing count
        histogram[words[0]]+=1

#print(histogram)
# yeeesh we then took it a lil further 

bigcount = None 
bigname = None 

for name, count in histogram.items():
    if bigname is None or count > bigcount:
        bigname = name
        bigcount = count

print(bigname, bigcount)        