# Ukadike Mikalino - 9 months ago - edited
# This was lovely too 


fhand = input('Enter File Name: ')
fh = open(fhand)
col = {}

for line in fh:
    line = line.rstrip()
    Ls = line.split()

# because the code accesses Ls[5], the length check should be len(Ls) < 6 rather than < 3 to avoid an index error on shorter lines
    if len(Ls) < 3 or Ls[0] != 'From': continue
#    print(Ls)

    cat = Ls[5]
    print(cat)

    sct = cat.split(':')
    psc = sct[0]
    col[psc] = col.get(psc, 0) + 1
    
#tup = []
# So tuples cant be sorted
# But using sorted would work to sort it out.
tup = sorted(col.items())

#for x,y in col.items():
#    tup.append((x,y))
#tup.sort()

for x,y in tup:
    print(x,y)
