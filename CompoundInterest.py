#Name: Jesse Stone
#Assignment: Compound Interest
#Reflection:    Share what you liked about this assignment?
#               Answer: In this assignment, I liked how it challenged me to understand the 
#               mathmatical side of programming.
#
#               Share what you struggled with?
#               Answer: In this assignment, I struggled to write my formula on one single line 
#               of Python. I have always stuggled with math and to make it simple for myself, 
#               I broke the formula down into seperate blocks of code. I also struggle with 
#               having the output state the timeframe in an integer and not a float while still 
#               being able to accept a float input.
#
#               Why did you have to use () on the formula to calculate FV? 
#               Answer: The () in the formula indicate everything inside of it is to be 
#               calculated by itself instead of the usual left-to-right for Python arithmetic. 
#               The principal amount is multipled by the result of adding 1 to the Interest Rate 
#               divided by the times it is compounded. The result of the () is then raised to the 
#               power of the compound multiplied by the amount of time the account will 
#               earn interest.
#
#               Share exactly three things you learned on this assignment: 
#               1. I learned how to use a comma inside of my format argument to add 
#                  a comma to the output.
#               2. I learned how to create a math formula in Python.
#               3. I learned how to correctly format inside the () in the formula used.




fPVJDS = float(input("Enter the starting principal:"))

fRInputtedJDS = float(input("Enter the annual Interest Rate:"))

fMJDS = float(input("How many times per year is the interest compounded:"))

fTJDS = float(input("For how many years will the account earn interest:"))

fRate = fRInputtedJDS / 100

fExp = fMJDS * fTJDS



fFVJDS = fPVJDS * (1 + fRate / fMJDS) ** fExp

print ("At the end of", fTJDS , "years, you will have", "$" , format(fFVJDS, ',.2f'))


