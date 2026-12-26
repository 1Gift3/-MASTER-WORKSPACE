spam_count = 0
spam_total = 0

#file_name = input('Enter the file name:')
# Changed to hard coded file name for testing purposes sinc e its saved already.
file = open('mbox-short.txt')

for line in file: 
    line = line.rstrip()
    
    if line.startswith('X-DSPAM-Confidence:'):
# Removed the int conversion from finding '.'         
#       dot_position = int(line.find('.'))
        dot_position = (line.find('.'))

        spam_count = spam_count + 1

# Interesting here that when line 12 is changed from . to : will then require to add 1 to the dot_position variable to get the correct float value.        
#  spam_total = spam_total + float(line[dot_position + 1:])  
# But without the : just using the dot_position variable will yield the correct float value.
# because the dot_position variable is already set to the correct index of the decimal point in the string. So when we use line[dot_position:] we are slicing the string from the decimal point to the end of the string, which gives us the correct float value      
        
        spam_total = spam_total + float(line[dot_position:])

print('Average spam confidence:', spam_total / spam_count)

