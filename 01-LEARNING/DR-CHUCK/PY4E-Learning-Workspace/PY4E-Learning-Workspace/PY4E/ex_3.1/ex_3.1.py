hrs = input("Enter Hours: ")
rt = input("Enter rate: ")

fh = float(hrs)
frt = float(rt)

#print(fh, frt)

if fh > 40: 
    #print("Overtime")
    rg = fh * frt
    ot = (fh - 40) * ( frt * 0.5)
    #print(ot, rg)
    x = rg + ot
else:
    #print("Regular")
    x = fh * frt
print( x )



