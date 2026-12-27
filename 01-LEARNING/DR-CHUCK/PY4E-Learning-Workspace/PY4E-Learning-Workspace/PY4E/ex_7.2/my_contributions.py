fname = input("Enter file name: ")
fh = open(fname)
count = 0
total = 0

for line in fh:

    if not line.startswith("X-DSPAM-Confidence:"):
        continue

    try:
# Interesting enough that the ,1 when removed still gives the same  results
# But now the 1 what is it is a maxsplit argument capping the number of splits to one, as mostly we gget 2 pieces
# It becomes a DEFENSIVE habit for the general "key:value" patterns 
        num_str = line.split(':', 1)[1].strip()
        number = float(num_str)
        #print("num_str")

    except (IndexError, ValueError):
        # Skip malformed lines silently
        continue
    count = count +1
    total = total + number

# tells the system you're done with the file, frees the buffer, and makes the file object unusable (any further .read()/.write() will raise ValueError)
# 
fh.close()

#print('Count:', count)
#print('Total:', total)
if count > 0:
    print('Average spam confidence:', total / count)
else:
    print('Average spam confidence: N/A')
