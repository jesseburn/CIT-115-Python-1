#Name: Jesse Stone
#Assignment: Grade Analyzer
#Reflection:    Share what you liked about this assignment?
#               Answer: I liked how this coding assignment challenged me more than the last and really needed me to stop and read 
#               each if statement to find the solution.
#
#               Share what you struggled with?
#               Answer: For this assignment, I struggled to figure out how to drop the lowest grade. All of the other aspects of 
#               this assignment such as storing the right variables and calculating the average were pretty straightforward for me.
#               
#               Share how you figured out how to drop the lowest grade and how many if statements:
#               Answer: After reading the Grade Analzer and reviewing the textbook chapter, I had to ask myself how to break the 
#               problem down to it's most basic nature. Is test 1 less than or equal to test 2? And is it less than or equal to 
#               test 3? So on and so forth until we find find if the lowest test to drop. I used muliple if/elif/else statements 
#               for this assignment. To calculate and drop the lowest grade, it was one if/elif/else statment that had 3 elif's.
#                       
#               Share exactly three things you learned on this assignment: 
#               1. On this assignment, I learned how to use "raise SystemExit".
#               2. I learned how to calculate the lowest grade by an if/elif/else statement and drop it.
#               3. I also learned how to properly nest multiple if/else and if/elif/else statements inside eachother.

#In the code below, I created variables to ask and store the user's name, test grades, and decision to drop the lowest grade or not. 
# I also created a variable to store the numer of grades. That way the number is set and I can just update the variable in the future.
iNameJDS = input("Name of person that we are calculating the grade for:")
iGrades = 0
iTestOneJDS = int(input("Test 1:"))
iTestTwoJDS = int(input("Test 2:"))
iTestThreeJDS = int(input("Test 3:"))
iTestFourJDS = int(input("Test 4:"))
dropGradeJDS = input("Do you wish to drop the lowest grade Y or N?")

#Below I created more variables to save the grades with their corresponding letter grade. Doing this, I can tell my if/elif/else 
# statement to cycle through the variables instead of the numbers themselves.
sGradeAPlus = 97.0
sGradeA = 94.0
sGradeAMin = 90.0
sGradeBPlus = 87.0
sGradeB = 84.0
sGradeBMin = 80.0
sGradeCPlus = 77.0
sGradeC = 74.0
sGradeCMin = 70.0
sGradeDPlus = 67.0
sGradeD = 64.0
sGradeDmin = 60.0
sGradeF = 59.0

#I nested my code in one if/elif/else statement. The if statement directly below checks to see if any of the test grades were less 
# than or equal to zero and if so quits running the program.
if iTestOneJDS <= 0 or iTestTwoJDS <= 0 or iTestThreeJDS <= 0 or iTestFourJDS <= 0:
    print("Test scores must be greater than 0")
    raise SystemExit

#This elif checks to see if the user wants to drop the lowest grade, if so then it runs another if/elif/else statement that cycles through 
# the list of grades to determine the lowest grade and then removes it by simply adding the rest of the tests into the total grade, 
# named fGradeTotal.
elif dropGradeJDS == "Y" or dropGradeJDS == "y":
    iGrades = 3
    if iTestOneJDS <= iTestTwoJDS and iTestOneJDS <= iTestThreeJDS and iTestOneJDS <= iTestFourJDS:
        fGradeTotal = iTestFourJDS + iTestThreeJDS + iTestTwoJDS
    
    elif iTestTwoJDS <= iTestOneJDS and iTestTwoJDS <= iTestThreeJDS and iTestTwoJDS <= iTestFourJDS:
        fGradeTotal = iTestFourJDS + iTestThreeJDS + iTestOneJDS

    elif iTestThreeJDS <= iTestOneJDS and iTestThreeJDS <= iTestTwoJDS and iTestTwoJDS <= iTestFourJDS:
        fGradeTotal = iTestFourJDS + iTestTwoJDS + iTestOneJDS

    elif iTestFourJDS <= iTestOneJDS and iTestFourJDS <= iTestThreeJDS and iTestFourJDS <= iTestTwoJDS:
        fGradeTotal = iTestTwoJDS + iTestThreeJDS + iTestOneJDS

    else:
        print("System Error")

#In this code block below, we calculate the grade average by dividing the grade total by the number of grades, in this case, three. 
# Then it prints the output average that's formatted one decimal place.
    fGradeAve = fGradeTotal / iGrades
    print(iNameJDS, "test average is:", format(fGradeAve,'.1f'))

#In order to find the letter grade, I created an if/elif/else statment to check the number of the average grade. If it is less than or 
# equal to a letter it will print out that letter grade.
    if fGradeAve >= sGradeAPlus:
            print("Letter grade for the test is: A+")
    elif fGradeAve >= sGradeA:
            print("Letter grade for the test is: A")
    elif fGradeAve >= sGradeAMin:
            print("Letter grade for the test is: A-")
    elif fGradeAve >= sGradeBPlus:
            print("Letter grade for the test is: B+")
    elif fGradeAve >= sGradeB:
            print("Letter grade for the test is: B")
    elif fGradeAve >= sGradeBMin:
            print("Letter grade for the test is: B-")
    elif fGradeAve >= sGradeCPlus:
            print("Letter grade for the test is: C+")
    elif fGradeAve >= sGradeC:
            print("Letter grade for the test is: C")
    elif fGradeAve >= sGradeCMin:
            print("Letter grade for the test is: C-")
    elif fGradeAve >= sGradeDPlus:
            print("Letter grade for the test is: D+")
    elif fGradeAve >= sGradeD:
            print("Letter grade for the test is: D")
    elif fGradeAve >= sGradeDmin:
            print("Letter grade for the test is: D-")
    else:
            print("Letter grade for the test is: F")

#This elif statement is much simpler due to not having to code an if/elif/else to drop the lowest grade. 
# The elif asks if the lowest grade will be dropped, if not, then there's four grades to calculate the average so 
# it divides the average of all four by adding them together and diving by four. This also prints the formatted output.
elif dropGradeJDS == "N" or dropGradeJDS == "n":
    iGrades = 4
    fGradeTotal = iTestOneJDS + iTestTwoJDS + iTestThreeJDS + iTestFourJDS
    fGradeAve = fGradeTotal / iGrades
    print(iNameJDS, "test average is:", format(fGradeAve,'.1f'))

#This if/elif/else is the same as the one about which cycles through the average grade to determine the letter grade.
    if fGradeAve >= sGradeAPlus:
            print("Letter grade for the test is: A+")
    elif fGradeAve >= sGradeA:
            print("Letter grade for the test is: A")
    elif fGradeAve >= sGradeAMin:
            print("Letter grade for the test is: A-")
    elif fGradeAve >= sGradeBPlus:
            print("Letter grade for the test is: B+")
    elif fGradeAve >= sGradeB:
            print("Letter grade for the test is: B")
    elif fGradeAve >= sGradeBMin:
            print("Letter grade for the test is: B-")
    elif fGradeAve >= sGradeCPlus:
            print("Letter grade for the test is: C+")
    elif fGradeAve >= sGradeC:
            print("Letter grade for the test is: C")
    elif fGradeAve >= sGradeCMin:
            print("Letter grade for the test is: C-")
    elif fGradeAve >= sGradeDPlus:
            print("Letter grade for the test is: D+")
    elif fGradeAve >= sGradeD:
            print("Letter grade for the test is: D")
    elif fGradeAve >= sGradeDmin:
            print("Letter grade for the test is: D-")
    else:
            print("Letter grade for the test is: F")

#If the user enters something other than "Y, y, n, N" then the program will quit.
else:
    print("Enter Y or N to Drop the Lowest Grade")
    raise SystemExit