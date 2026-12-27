#file = open('romeo.txt').read()
#fname = read('file')
#print('fname')

han  = open('mbox-short.txt'). read()

for line in han:
    line = line.rstrip()
    wds = line.split()
    print('Words:', wds)
    if wds [0] != 'From' :
        print('Ignore')
        continue
    print(wds[2]) 


