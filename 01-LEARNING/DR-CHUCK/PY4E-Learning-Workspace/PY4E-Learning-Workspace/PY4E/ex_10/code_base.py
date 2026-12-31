# John Kole - about a month ago
# 

file_name = input("Enter file name: ")

if len(file_name) < 1 : file_name = "mbox-short.txt"

try:
    file_handle = open(file_name)
except:
    print("File cannot be opened:", file_name)
    exit()

# Original code: count messages by sender and print the most frequent sender.
# counts_email = dict()
#
# for line in file_handle:
#     line = line.rstrip()
#     if line.startswith("From "):
#         words = line.split()
#         email = words[1]
#         counts_email[email] = counts_email.get(email, 0) + 1
#
# newlist = list()
# for email, count in counts_email.items():
#     newlist.append((count, email))
#
# commits = sorted(newlist, reverse=True)
# for count, email in commits[0:1]:
#     print(email, count)

# Count messages by the hour they were sent.
counts_hour = dict()

for line in file_handle:
    line = line.rstrip()
    if line.startswith("From "):
        words = line.split()
# Oooh so  [5] gets the sixth word, remmeber lists starts from 0. So thats the 5th word   
# But the way its used in here along with splitting, actually just geeting the word.     
        hour = words[5].split(":")[0]
        counts_hour[hour] = counts_hour.get(hour, 0) + 1

for hour, count in sorted(counts_hour.items()):
    print(hour, count)
    