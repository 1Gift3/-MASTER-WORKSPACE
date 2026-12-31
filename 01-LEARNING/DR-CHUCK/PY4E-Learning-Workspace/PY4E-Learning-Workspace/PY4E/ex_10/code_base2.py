# el kacimi ahmed - about a year ago


count = {}
name = input("Enter file:")
if len(name) < 1:
    name = "mbox-short.txt"
handle = open(name)
for line in handle:
    line=line.rstrip()
    if line.startswith("From "):
        words=line.split()
        time = words[5]
        time_parts = time.split(":")
        hour = time_parts[0]

        count[hour] = count.get(hour,0)+1
# yeeesh i wasn't getting what this prints 
# it prints the running ccount for the current hour each time the program finds a matching 'from' line.
#        print(count[hour])


t= count.items()
hrs= sorted(t)
# print(hrs)

for k,v in hrs:
    print(k,v)
    