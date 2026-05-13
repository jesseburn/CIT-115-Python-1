# Name: Jesse Stone
# Assignment: Real Estate with Lists
# Reflection:   Share what you liked about this assignment?
#               Answer: One thing I liked in about this assignment was that it allowed us to break away from the heavy use of 
#                       functions and use loops and lists instead.
#
#               Share what you struggled with?
#               Answer: For this assingment I struggled to write a loop to cycle through the inputs and print 
#                       them in a formatted line.
#
#               What is a list and how does it work?
#               Answer: A list in Python is a list of stored variables that can be entered from a user or from the programmer. 
#                       These lists can be mutated by the programmer whereas a tuple cannot be mutated.
#
#               Give an example of how a list could be used in one of your previous projects
#               Answer: I think a list would have been good for the planetary weights coding assignment. For this assignment, the planets and weights could have been stored 
#               in a list and then a loop could be writen to cyle through that list and output the items.


# Create function named getFloatInput to ask input validation
def getFloatInput(sInput):
    while True:
        try:
            sUserInput = float(input(sInput))
            # Error handling for function validation
            if sUserInput <= 0:
                print("Please enter a positive numeric value")
                continue
            
            return sUserInput
        except ValueError:
            print("Please enter a positive numeric value")

#Creating getmedian function to calculate information inputted via if/else statement 
def getMedian(salesListVal):
    sortedList = len(salesListVal)
    salesListVal.sort()
    if sortedList % 2 == 1:
        return salesListVal[sortedList // 2]

    else:
        sMedianOne = sortedList // 2
        sMedianTwo = sMedianOne - 1
        return (salesListVal[sMedianOne] + salesListVal[sMedianTwo]) / 2

# Main function
def main():
#Created an empty list called salesList to store the user's inputs
    salesList = []

#While loop and if/else statement to cycle through inputs and append them to the list. Also using "y" or "n" to continue input 
# or break through loop
    while True:
        fSalesPriceJDS = getFloatInput("Enter property sales value:")
        salesList.append(fSalesPriceJDS)

        while True:
            sInputTwo = input("Enter another value Y or N:").strip().lower()
            if sInputTwo == "y":
                break
            elif sInputTwo == "n":
                break
            else:
                print("Invalid Input. please enter 'Y' or 'N':")

        if sInputTwo == 'n':
            break

    salesList.sort()
#Printing sales information for data entered
    print("Sorted Sales Data:")
    for sale in salesList:
        print("$", format(sale, '.2f'))
#Savings sales information in variables
    minSale = min(salesList)

    maxSale = max(salesList)

    totalSale = sum(salesList)

    aveSale = totalSale / len(salesList)

    medSale = getMedian(salesList)

    commission = totalSale * 0.03
#Printing formatted output for the sales caculations
    print("Minimum", "$", format(minSale, '.2f'))
    print("Maximum", "$", format(maxSale, '.2f'))
    print("Total", "$", format(totalSale, '.2f'))
    print("Average", "$", format(aveSale, '.2f'))
    print("Median", "$", format(medSale, '.2f'))
    print("Commission", "$", format(commission, '.2f'))


main()

