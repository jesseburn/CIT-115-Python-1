#Name: Jesse Stone
#Assignment: Paint Estimator
#Reflection:    Share what you liked about this assignment?
#               Answer: I liked how this assignment challenged me with multiple aspects on different chapters.
#
#               Share what you struggled with?
#               Answer: For this assignment, I struggled to create the output file for ShowEstimate. Continually reading the 
#               textbook and going through the weekly content helped.
#               
#               Explain in your own words what a function is and how to code and use one:
#               Answer: To me, a function is essentially a set off instructions with a stored name that you can call when 
#               needed in a program. I think of functions as variables that store instructions for the program instead of a simple value.
#               Both are named so this helps me correlate the two.
#                       
#               In your own words, share 2 reasons why you should code functions: 
#               1. One reason everyone should use functions is because they allow you to shorten the amount of code 
#               written when called regularly.
#               2. Another reason to use functions is that when creating seperate blocks of code (functions)for your program, 
#               it's easier to locate a problem when debugging one function at a time. Debugging is much easier.



#Import math to do calculations with .ceil
import math

#Create function named getFloatInput to ask input validation
def getFloatInput(sInput):
    while True:
        try:
            sUserInput = float(input(sInput))
            if sUserInput <= 0:
                print("Please enter a positive numeric value")
            else:
                return sUserInput
        except ValueError:
            print("Please enter a positive numeric value")
#Calculate amount of paint needed in a named function
def getGallonsOfPaint(fSquareFeetInput, fFeetGalInput):
    return math.ceil(fSquareFeetInput / fFeetGalInput)
#Calculate the labor hours needed in a named function
def getLaborHours(fLaborHoursPerGallon,fTotalGallons):
    return fLaborHoursPerGallon * fTotalGallons
#Calculate labor cost in a named function
def getLaborCost(fLaborHoursPerGallon, fLaborHoursCostInput):
    return fLaborHoursPerGallon * fLaborHoursCostInput
#Calculate paint cost needed in a named function
def getPaintCost(fTotalGallons, fGalPriceInput):
    return fTotalGallons * fGalPriceInput
#Relates state entered with sales tax for said state
def getSalesTax(job_State):
    if job_State == "CT" or job_State == "VT":
        return 0.06
    elif job_State == "MA":
        return 0.0625
    elif job_State == "ME":
        return 0.085
    elif job_State == "RI":
        return 0.07
    else:
        return 0.0
    
#Function created to calculate the cost estimate of the paint project while using information from the functions created.
def showCostEstimate(iTotalGal, fTotalLaborHrs, fTotalPaintCost,
fTotalLaborCost, fTax, sCustomerLastName):
    fTotalTax = fTax * (fTotalLaborCost + fTotalPaintCost)
    fTotalCost = fTotalTax + fTotalLaborCost + fTotalPaintCost
    sFileName = f"{sCustomerLastName}_PaintJobOutput.txt"

# Output paint results to the screen with file
    print(f"Gallons of paint: {iTotalGal}")
    print(f"Hours of labor: {fTotalLaborHrs:.1f}")
    print(f"Paint charges: ${fTotalPaintCost:,.2f}")
    print(f"Labor charges: ${fTotalLaborCost:,.2f}")
    print(f"Tax: ${fTotalTax:,.2f}")
    print(f"Total cost: ${fTotalCost:,.2f}")

# Open file and write paint results nicknaming file ¨p¨ for paint
    with open(sFileName, "w") as p:

        p.write(f"Gallons of paint: {iTotalGal}\n")
        p.write(f"Hours of labor: {fTotalLaborHrs:.1f}\n")
        p.write(f"Paint charges: ${fTotalPaintCost:,.2f}\n")
        p.write(f"Labor charges: ${fTotalLaborCost:,.2f}\n")
        p.write(f"Tax: ${fTotalTax:,.2f}\n")
        p.write(f"Total cost: ${fTotalCost:,.2f}\n")

    print(f"File: {sFileName} was created.")
#Main function to gather inputs and save as variables
def main():
    fSquareFeetInput = getFloatInput("Enter wall space in square feet:")

    fGalPriceInput = getFloatInput("Enter paint price per gallon:")

    fFeetGalInput = getFloatInput("Enter feet per gallon:")

    fLaborHoursInput = getFloatInput("How many labor hours per gallon:")

    fLaborHoursCostInput = getFloatInput("Labor charge per hour:")

    sJobState = input("State job is in:")

    sCustomerLastName = input("Customer's last name:")
    iTotalGal = getGallonsOfPaint(fSquareFeetInput, fFeetGalInput)
    fTotalPaintCost = getPaintCost(iTotalGal, fGalPriceInput)
    fTotalLaborHrs = getLaborHours(fLaborHoursInput, iTotalGal)
    fTotalLaborCost = getLaborCost(fTotalLaborHrs, fLaborHoursCostInput)
    fTax = getSalesTax(sJobState)

    showCostEstimate(iTotalGal, fTotalLaborHrs, fTotalPaintCost, fTotalLaborCost, fTax, sCustomerLastName)

main()














