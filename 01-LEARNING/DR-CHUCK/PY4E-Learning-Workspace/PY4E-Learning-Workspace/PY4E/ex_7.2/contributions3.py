fname = input('enter file name: ')
fh = open(fname)
count = 0
total = 0

for line in fh:
     if line.startswith('X-DSPAM-Confidence: '):
         line = line.rstrip()
         pos = line.find(':')
# Interesting enough my guy is using here string slicing to : the end 
# Nice move thou         
         fpos = line[pos + 1:]
         number = float(fpos)
        
         count = count + 1
         total = total + number
avarage = total / count
         
print('Avarage spam confidence: ', avarage)