#Name: Jesse Stone
#Assignment: Temp Converter
#Reflection:    Share what you liked about this assignment?
#               Answer: I liked how this assignment challenged me to nest if/else and if/elif/else statements.
#
#               Share what you struggled with?
#
#               Answer: I struggled at first and only used if/else statements while nesting them inside eachother but the 
#                       output would always read the message stating to enter an "F" or a "C", even if the temperature was 
#                       converted properly. I started really reading the if statements and then nested an elif inside one, then 
#                       noticed that it worked correctly and contiued to edit my code with elif statemnents.
#               
#               Explain how the if/else and if/elif/else works and how they differ. Which one you code for this assignment?
#
#               Answer: If/else statements work by asking a simple question and the output result depends only on that one question. 
#                       If you like driving, get a car, else, use public transportation. If the user likes driving then they 
#                       should get a car, if their response is anything other than yes then the
#                       statement will default to "use public transportation". If/elif/else statements work by asking another if 
#                       statement before the else code runs. If you like driving, get a car, elif, do you like biking, if 
#                       so get a bike, else, use public transportation. For this assignment, I used both if/else and if/elif/else 
#                       statements. I wrote an if/elif/else statement and inside the if/elif I wrote an if/else statement.

#                       

#               Share exactly three things you learned on this assignment: 
#               1. I learned how to nest if/elif/else statements properly
#               2. I learned that even if the code looks like it should work, continue to read it over until you find 
#                  a way to improve it. Saying the line of code over and over again until something doesn't sound right 
#                  or make sense.
#               3. I learned how to use the or operator properly in if statements.

# This is my welcome message with my name as it's my temp converter
print("Jesse Stone's temp converter")

# The first line asks the user to input a temperature and saves the response as a variable named "fTempEnteredJDS", then converts 
# the input to a float number. 
fTempEnteredJDS = float(input("Enter a temperature:"))

# This line asks the user for an input for Fahrenheit or Celcius and saves the input into a variable called "sUnitJDS"
sUnitJDS = input("Is the temp 'F' for Fahrenheit of 'C' for Celcius?:")



if sUnitJDS == "f" or sUnitJDS == "F":
# After determining if the user entered an "f" or an "F", I nested another if/else statement to determine if the temperature is 
# less or equal to 212.If so it executes the formula below to convert the temperature. Once converted, it is printed and fromatted 
# 1 decimal.

    if fTempEnteredJDS <= 212:
        fTemp = (5.0 / 9) * (fTempEnteredJDS - 32)
        print("The Celsius equivalent is :", format(fTemp,'.1f'))
    else:

# If the temperature inputted is above 212 degrees Celcius, the statement will print a message stating it cannot be 
# greater than 212.
        print("Temp can not be > 212")

# Here I used a elif statement to determine if the letter inputted is a "c" or "C". If so, I neseted another if/else statement 
# to convert the temperature using the formula below. Once again, the output is printed and formatted 1 decimal. 
elif sUnitJDS == "c" or sUnitJDS == "C":
    if fTempEnteredJDS <= 100:
        fTemp =  ((9.0 / 5.0) * fTempEnteredJDS) + 32
        print("The Fahrenheit equivalant is:",format(fTemp,'.1f'))
    else:

# If the temperature entered is above 100 degrees Fahrenheight, a message will print stating it cannot be greater than 100 degrees.
        print("Temp can not be > 100")

# The last else statement is tied to the first if statement asking if the entered input is an "f" or an "F", if not then the 
# message will print saying "you must enter an F or C".
else:
    print("You must enter an F or a C")
