# Name: Jose Vasquez
#Assignment: Grade Analyzer 
#Reflection:
#This assignment helped me practice using if/elif statements.
#To control program logic and calculate averages.
#I struggled most with figuring out how to drop the lowest grade without the () function.
#I figured it out by using if statements and determining which score was the lowest before calculating the average.
#3 things I learned:
#How to validate user input using if statements
#How to compare values to find the lowest number 
#How to determine letter grades using conditional logic

sNameJV = input("Name of person that we are calculating the grades for: ")

iTest1JV = int(input("Test 1: "))
iTest2JV = int(input("Test 2: "))
iTest3JV = int(input("Test 3: "))
iTest4JV = int(input("Test 4: "))

if iTest1BLC < 0 or iTest2JV < 0 or iTest3JV < 0 or iTest4JV < 0:
    print("Test scores must be greater than 0")
    sys.exit()

sDropJV = input("Do you wish to Drop the lowest grade Y or N? ")

if sDropJV != "Y" and sDropJV != "N":
    print ("Enter Y or N to Drop the Lowest Grade.")
    sys.exit()

if sDropJV == "Y":

   if iTest1JV <= iTest2JV and iTest1JV <= iTest3JV and iTest1JV <= iTest4JV:
        fAverageJV = (iTest2JV + iTest3JV + iTest4JV) / 3

   elif iTest2JV <= iTest1JV and iTest2JV <= iTest3JV and iTest2JV <= iTest4BLC:
        fAverageJV = (iTest1JV + iTest3JV + iTest4JV) / 3

   elif iTest3JV <= iTest1JV and iTest3JV <= iTest2JV and iTest3JV <= iTest4JV:
        fAverageJV = (iTest1JV + iTest2JV + iTest4JV) / 3

   else:
        fAverageJV = (iTest1JV + iTest2JV + iTest3JV) / 3

else:
    fAverageJV = (iTest1JV + iTest2JV + iTest3JV + iTest4JV) / 4


# Determine letter grade
if fAverageJV >= 97:
    sGradeJV = "A+"
elif fAverageJV >= 94:
    sGradeJV = "A"
elif fAverageJV >= 90:
    sGradeJV = "A-"
elif fAverageJV >= 87:
    sGradeJV = "B+"
elif fAverageJV >= 84:
    sGradeJV = "B"
elif fAverageJV >= 80:
    sGradeJV = "B-"
elif fAverageJV >= 77:
    sGradeJV = "C+"
elif fAverageJV >= 74:
    sGradeJV = "C"
elif fAverageJV >= 70:
    sGradeJV = "C-"
elif fAverageJV >= 67:
    sGradeJV = "D+"
elif fAverageJV >= 64:
    sGradeJV = "D"
elif fAverageJV >= 60:
    sGradeJV = "D-"
else:
    sGradeJV = "F"



print(sNameJV + " test average is: " + format(fAverageJV, ".1f"))
print("Letter Grade for the test is: " + sGradeJV) 
   
