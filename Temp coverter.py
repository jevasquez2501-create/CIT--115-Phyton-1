# Name: Jose Vasquez
# Assignment: Temp converter
#Reflection:
#What did you like about the assignment?
#I liked how we used math to covert temperatures using phyton.
#What did you struggle with?
# I struggled with the decimals and how to place them in the right order.
#An if/else statement one condition if true or false
#if/elif/else statement allows checking multiple conditions in order.
#I Used if/else/elif because the program had to check multiple cases such as fahrenheit, Celsius.
#3 things I learned:
#how to use if/elif/ and else
#how to format numbers to decimals

print("Jose's Temperature converter")

tempEnteredJV = float(input("Enter temperature:"))

scaleEnteredJV = input("Is the temp F for fahrenheit or C for Celsius? ")

if scaleEnteredJV != "F" and scaledEnteredJV != "f" and scaledEnteredJV != "C" and scaledEnteredJV !="c":
    print("you must enter a F or C")

elif scaleEnteresJV == "F" or scaleEnteredJV == "f":
     if tempEnteredJV >212:
         print("Temp cannot be >212")

         if tempEnteredJV <212:
            Celsius = (5.0/9)* (temp-32)
         else: print(" The Celsius equivalent is:", format( resultVariable, ".1f"))
elif scaleEnteredJV == "C" or scaleEnteredBLC == "c":
    if tempEnteredJV > 100:
        print ("temp cannot be > 100")
    else: print (" The fahrenheit equivalent is:"), format(resultVariable, ".1f")

                    
