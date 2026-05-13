#Name: Jesse Stone
#Assignment: Planetary Weights
#Reflection:    Share what you liked about this assignment?
#               Answer: I liked how straight forward and relatively simple this coding assignment was.
#               I found it perfect for beginners.
#
#               Share what you struggled with?
#               Answer: For this project, I struggled with formatting the output as it needed to be in the assignment details. 
#               I thought I needed to format the the function using '{:10}' but found that it was unnecessary as adding spaces 
#               accomplished the desired output.
#
#               Explain specifically how you used the Python formatting opitons to align
#               the output. 
#               Answer: As stated previously, I had added spaces to my code in order to format it. Specifically adding spaces 
#               at end of the strings on my print funciton for weights on each planet.
#
#               Share exactly three things you learned on this assignment: 
#               1. Adding spaces to strings is just as good at formatting as other options.
#               2. No need to create two variables to ask a user for input and convert it into a data type. One variable is better.
#               3. Stating variables with and "s", "i", or "f" to indcate there date type. I have used JavaScript and that 
#               is seen as often.

#Variables that start with an "s" contain strings and variables that start with "f" contain floating numbers
#I have added my initials to the end of the variables, they are JDS

#listed below are the named constants for the planets with their surface gravity factor using floating numbers.

fMercuryGravity = 0.38

fVenusGravity = 0.91

fMoonGravity = 0.165

fMarsGravity = 0.38

fJupiterGravity = 2.34

fSaturnGravity = 0.93

fUranusGravity = 0.92

fNeptuneGravity = 1.12

fPlutoGravity = 0.066

#The code below asks the user to input their name and then converts the input into a string date type and stores
#it in variable named sInputtedNameJDS.
sInputtedNameJDS = str(input("What is your name:"))

#The code below asks the user to input their weight and then converts the input into a float date type and stores
#it in a varible named fWeightEnteredJDS.
fWeightEnteredJDS = float(input("What is your weight:"))


#The code below asks calculates the users weight for the planets by multiplyig the weight entered by the surface gravity 
#factor of each planet and then stores it into a variable.

fMercuryWeightJDS = fWeightEnteredJDS * fMercuryGravity

fVenusWeightJDS  = fWeightEnteredJDS * fVenusGravity

fMoonWeightJDS = fWeightEnteredJDS * fMoonGravity

fMarsWeightJDS = fWeightEnteredJDS * fMarsGravity

fJupiterWeightJDS = fWeightEnteredJDS * fJupiterGravity

fSaturnWeightJDS = fWeightEnteredJDS * fSaturnGravity

fUranusWeightJDS = fWeightEnteredJDS * fUranusGravity

fNeptuneWeightJDS = fWeightEnteredJDS * fNeptuneGravity

fPlutoWeightJDS = fWeightEnteredJDS * fPlutoGravity


#The code below prints the users inputted name and concatenates the name with text.
print (sInputtedNameJDS, "here are your weights on our Solar System's planets:")

#The code below prints out a formatted text indicating the users weight on each planet.

print ("Weight on Mercury:   " , format(fMercuryWeightJDS, '10.2f'))
print ("Weight on Venus:     " , format(fVenusWeightJDS, '10.2f'))
print ("Weight on the Moon:  " , format(fMoonWeightJDS, '10.2f'))
print ("Weight on Mars:      " , format(fMarsWeightJDS, '10.2f'))
print ("Weight on Jupiter:   " , format(fJupiterWeightJDS, '10.2f'))
print ("Weight on Saturn:    " , format(fSaturnWeightJDS, '10.2f'))
print ("Weight on Uranus:    " , format(fUranusWeightJDS, '10.2f'))
print ("Weight on Neptune:   " , format(fNeptuneWeightJDS, '10.2f'))
print ("Weight on Pluto:     " , format(fPlutoWeightJDS, '10.2f'))

