file = open('mbox-short.txt')
readf = file.read()
print(readf)
count = 0
total = 0

for line in readf:
    if not line.startswith('X-DSPAM-Confidence:'):
        print(line)
    continue
    words = line.split()

    total = total + float(words[1])
    count = count + 1
    print("Average spam confidence:", total / count)