str = 'X-DSPAM-Confidence: 0.8475'

colon_pos = str.find(':')
#print(colon_pos)
# Thats the string we pul l out after the colon
# We can use +2 or +1 and still get the value because there is a space after the colon
# ooh colon there is for the slice syntax " continue to the end"
piece = str[colon_pos + 1:]
#print(piece)
str_value = float(piece)
# Couldnt have a string value without converting it to a float first
print(str_value)  
