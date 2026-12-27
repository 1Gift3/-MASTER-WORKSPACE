#file =input("Enter file name:")
nfile =open("romeo.txt").read()
#list_words = list() #empty list
# Changed list to a emppyty list simplicity.
    
list_words = ['and']
afile= nfile.split()
    
    
for word in afile:
     if word not in list_words:
        list_words.append(word)
        list_words.sort()
    
    # Here was trying to look for words already in the file but the above allows them to be added as the availe themselves in the file.
    
    #for word in afile:
    #    if word in list_words:
    #       list_words.append(word)
    #        list_words.sort()
    
print(list_words) 
        