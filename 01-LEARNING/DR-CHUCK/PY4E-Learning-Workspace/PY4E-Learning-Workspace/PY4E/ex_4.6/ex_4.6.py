# defining function to compute pay based on hours and rate
def computepay(hrs, rt):
    #print( "Inside computepay function")

#print(fh, frt)
# So Here we are calculating pay    
    if hrs > 40:
        #print("Overtime")
        regular_pay = hrs * rt
        overtime_pay = (hrs - 40) * (rt * 0.5)
        #print(overtime_pay, regular_pay)
        x = regular_pay + overtime_pay
    else:
      #print("Regular")
        x = hrs * rt   
    return x
# Handling input error should one input not an inte
try: 
    hrs = float(input("Enter Hours: "))
    rt= float(input("Enter rate: "))
except:
    print("Error: Please enter numeric values for hours and rate.")
    quit() 

x =computepay(hrs, rt)

print( "Pay:", x )
