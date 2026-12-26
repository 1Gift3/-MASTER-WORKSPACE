file = open('mbox-short.txt')
readf = file.read()
print(readf)

count = 0
total = 0

# What this iteration seems to only yield one char at a time not one line
#for line in readf:
#    if not line.startswith('X-DSPAM-Confidence:'):
#        #print(line)
#        words = line.split()
#        continue
#    else:
#        total = total + float(words[1])
#        count = count + 1
#print("Average spam confidence:", total / count)

for line in readf.splitlines():
    if line.startswith('X-DSPAM-Confidence:'):
        words = line.split()
        total = total + float(words[1])
        count = count + 1

if count:
    print(total/ count) 

else:
    print("No lines found starting with 'X-DSPAM-Confidence:'")        
