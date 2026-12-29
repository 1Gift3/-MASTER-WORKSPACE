# I found this in my code on the platform of dr chuck written by me
# i dont remember any
# Made some changes which were rooky mistakes, but all good.

file = open ('mbox-short.txt')

handlef = file

dicks = dict()

for word in handlef:
    if not word.startswith('From:'):
       continue
    words = word.split()
    mail = words[1]
    dicks[mail] = dicks.get(mail, 0) + 1

Min_1 = 0
Max_2 = 0

for mail, count in dicks.items():
    if count > Min_1:
        Min_1 = count
        Max_2 = mail
print(Max_2, Min_1)


