#Jose Vasquez
#Compound Interest
#Reflection: I Liked learning how to calculate future value using phyton.
#3 things I learned:
#To float values in phyton.
#How to convert percentages into decimals.
#How to format numbers as currency.

# Promt user for values
fPVJV = float(input("Enter the starting principal: "))
fRJV = float(input("Enter the annual interest rate: "))
iMJV = int(input ("How many times per year is the interes compounded? "))
fTJV = float(input("For how many years will the account earn interest? "))

# Convert interest rate to decimal
fRateJV = fRJV / 100

# Calculate future value
fFJV = fPVJV * (1 + (fRateJV / iMJV)) ** (iMJV * fTJV)

# Display result
print("At the end of", fTJV, "years you will have $", format(fPVJV, ",.2f")) 
