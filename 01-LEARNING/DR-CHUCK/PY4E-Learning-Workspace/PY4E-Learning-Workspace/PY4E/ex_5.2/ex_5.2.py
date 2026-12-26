#Assigning initial values to variables = this is important to avoid errors when comparing values, because if we don't assign initial values, the program will throw an error when it tries to compare a value with None.
#Also used None instead of 0 because 0 is a valid number and we want to find the largest and smallest numbers, so we don't want to exclude 0 from the comparison.
lgs = None
sml = None

# Writting infinite loop
while True: 
    sval = input("Enter your number:")
    if sval == "done":
        # Once the user enters "done", we break out of the loop and print the largest and smallest numbers.
        break
    # Or we try to convert the input to an integer and compare it with the current largest and smallest numbers. If the input is not a valid integer, we catch the exception and print an error message.
    try:
        # This handles input to be converted to an integer, if the input is not a valid integer, it will throw a ValueError and we will catch it and print an error message.
        value = int(sval)       

        if sml is None or value < sml:
            sml = value
        if lgs is None or value > lgs:
            lgs = value
        # Built in function valueerror is used to handle the exception when the input is not a valid integer.    
    except ValueError:
        print("Invalid input")
        continue

print("Maximum is", lgs)
print("Minimum is", sml)