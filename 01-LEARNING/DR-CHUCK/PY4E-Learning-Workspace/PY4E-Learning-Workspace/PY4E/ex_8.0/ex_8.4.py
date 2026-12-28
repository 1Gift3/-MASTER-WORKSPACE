#file =input("Enter file name:")
nfile =open("romeo.txt").read()
#list_words = list() #empty list
# Changed list to a emppyty list simplicity.

# Empty list to hold the words we find in the file.    
list_words = []
fhandle = nfile.split()
    
# Definite loop as we do know she's in there somewhere.    
# The a repeating (iteration) variable in a loop is 'word

# We have to specify where as in which file
for line in nfile:
# Here iwas abit confused with on what i was doing.

# afile= nfile.split()
# Now we checking to see if the word is already in the list of words we have found. If it is not, we add it to the list and sort the list.     
# We cant say here that if word is in the list as they didnt give
# Again here we are using 'in' which the variable will repeat thru the sequence
# 2 - The block or body of code is executed once for each value
# 3 - Moving thru all
# You forgot the same thing again 'not in' will need continue but 'in' Not needed.
    for word in fhandle:
         #continue
        if word not in list_words :
            list_words.append(word)
list_words.sort()
    
    # Here was trying to look for words already in the file but the above allows them to be added as the availe themselves in the file.
    
    #for word in afile:
    #    if word in list_words:
    #       list_words.append(word)
    #        list_words.sort()
    
print(list_words) 
        