#from numpy import number


#fname = input('Enter file name:')
fh = open('mbox-short.txt')

count = 0 
tot = 0.0

for line in fh:
    if line.startswith("X-DSPAM-Confidence:"):
        # print(line)
# i Think we can also use string slicing but instead of using the index of the decimal point, i used the index of the colon which says from the colon to the end of the string is the float value we want to extract. 
        number = float(line.split(':')[1])
        tot = number + tot 
        count = count + 1

# Can also put the calculations by print
# average = tot/count
print('Average spam confidence:', tot/count)


