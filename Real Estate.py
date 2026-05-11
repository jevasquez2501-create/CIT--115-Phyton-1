# Name: Jose Vasquez
# Assignment: Real Estate with Lists
# Reflection:
# I Liked how this assignment helped me understant how lists work and how to organize data.
# I struggled with validating input correctly.
# A list is collection of values stored in one variable, and it allows us to loop, sort, and calculate data easily.
# Example: In a previous project, I could use a list to store test scores and then calculate the average.

# Function to get valid float input
def getFloInputJV(promtJV):
    while True:
        try:
            valueJV = float(input(promtJV))
            if valueJV > 0:
                return valueJV
            else:
                print("Error: value must be greater than 0.")
        except:
            print("Error: please enter a numeric value.")

# Function to calculate median
def getMedianJV(valuesJV):
    valuesJV.sort()
    nJV = len(valuesJV)

    if nJV % 2 == 1:
        return valuesJV[nJV // 2]
    else:
        mid1JV = valuesJV[nJV // 2]
        mid2JV = valuesJV[nJV // 2 - 1]
        return (mid1JV + mid2JV) / 2
    
# Main Function
def mainJV(): 
    salesJV = []
    while True:
        priceJV = getFloInputJV("Enter property sales value:")
        salesJV.append(priceJV)

        while True:
            ChoiceJV = input("Enter another value Y or N:").lower()
            if choiceJV == 'n':
                break
            elif choiceJV == 'n':
                break
            else:
                print("please enter Y or N only.")
        if choiceJV == 'n':
            break
    # Sort list
    salesJV.sort()

    print("\nSorted Sales Values:")
    for sJV in salesJV:
        print(f"${sJV:.2f}")

    #Calculations
    minimumJV = min( salesJV )
    minimumJV = max( salesJV )
    totalJV = sum( salesJV)
    averageJV = totalJV / len(salesJV)
    medianJV = getMedianJV(salesJV)
    commisionmJV = totalJV * 0.03

    print(f"\nMinimum: ${minimumJV:.2f}")
    print(f"Maximum: ${maximumJV:.2f}")
    print(f"Total: ${totalJV:.2f}")
    print(f"Average: ${medianJV:.2f}")
    print(f"Median: ${mediaJV:.2f}")
    print(f"Commission: ${commisionJV:.2}")


mainJV()
    
            
    
