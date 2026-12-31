# Dr chucks code segment
#

handle = open ("mbox-short.txt")
counts = dict()

for line in handle:
    wds = line.split()
    if len(wds) < 5 : continue
   
    if wds[0] != "From" : continue 
# I wanted to see what comes from the code especially taking that < 5   
#    print(wds)

    when = wds[5]
#    print(when)
    tics = when.split(":")
    if len(tics) != 3 : continue
# Here we taking that first sub which are hours
    hour = tics[0]
    counts[hour] = counts.get(hour, 0) + 1
#    print(counts[hour])

# yes Chuck here ddnt just create a new tuple but already computing as creating.
# So Chuck on his code knowing that we cant sort a tuple created a new list with already, assigning the dictionary 
lst = list(counts.items())
lst.sort()

for key, val in lst:
    print(key,val)

# This is another approach, i was confused abit by the list, thinking only a list can be sorted.
# a dictionary itself cannot be sorted in place, but you can use sorted() on a dictionary.

# We get the items as a dict .items
#lst = sorted( counts.items())
#for hour, count in lst:
#    print(hour, count)
