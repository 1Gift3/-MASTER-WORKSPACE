# Dr chucks way 

han = open('mbox-short.txt')

for line in han:
    line = line.rstrip()
    wds = line.split()

# Now the gardian statement is used to check if the first word in the line is not equal to 'From' then ignore the line and continue to the next line.
# Used in a compound statement to check if the first word in the line is not equal to 'From' then ignore the line and continue to the next line.
    if len(wds) < 3 or wds[0] != 'From' :
        continue

    print(wds[2])
