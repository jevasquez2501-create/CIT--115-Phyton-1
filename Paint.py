# Name: Jose Vasquez
# Assignmet: Paint Estimator
# Reflection: Share what you liked about this assignment?
# I liked how different functions work together to solve one big problem
# like for example calculating paint cost, labor and total cost.

#Share what you struggled with?
#I struggled with making sure I organized all the functions and passing the correct values between them.

#Explain in your own words what function is and how to code and use one?
#A function is a block of code that performs a specific task and can be reused multiple times.

#2 reasons you should code functions:
#Help organize and easier to understand 
#it allows to reuse code instead of repeating the same logic multiple times.

#1. input validation function
def getFloatInput(spromptJV):
    while True:
        try:
            fValueJV = float(input(prompt))
            if fValueJV <= 0:
                print ("Value must be positive abd bob-zero.")
            else:
                return fValueJV
        except:
                print("Invalid input. Enter a number.")
#2. Gallons needed
def getGallonsOfPaint(fSquareFeetJV, fFeetPerGallonJV):
    return math.ceil(fSquareFeetJV / fFeetPerGallonJV)
#3. Labor hours
def getLaborHours(fHoursPerGallonJV, iGallonsJV):
    return fHoursPerGallonJV * iGallonsJV
#4 Labor cost
def getLaborCost(fHoursJV, fRateJV):
    return fhoursJV * frateJV
#5 Paint cost
def getPaintCost ( fGallonsJV, gPriceJV):
    return fGallonsJV * fPriceJV
#6. Sales tax
def getSalesTax( fStateJV):
    sStateJV = sStateJV.upper()
    if sStateJV == "CT":
        return 0.06
    elif sStateJV == "MA":
        return 0.0625
    elif sStateJV == "ME":
        return 0.085
    elif sStateJV == "NH":
        return 0
    elif sStateJV == "RI":
        return 0.07
    elif sStateJV == "VT":
        return 0.06
    else:
        return 0

#7. Output function
    def showCostEstimate(slastNameJV, iGallons,fHoursJV, fPaintCostJV, fLaborCostJV, fTaxRateJV):
        tax = (fPaintCostJV + fLaborCostJV) * fTaxRateJV
        total = fPaintCostJV + fLaborCostJV + fTaxJV

        print(f"\nGallons of paint: {iGallonsJV}")
        print(f"Hours of labor: {fHoursJV:1f}")
        print(f"Paint charges: ${fPaintCostJV:.2f}")
        print(f"Labor charges: ${fLaborCostJV:.2f}")
        print(f"Tax: ${fTaxJV:.2f}")
        print(f"total cost: ${ftotalJV:.2f}")

