#Name: Jesse Stone
#Assignment: Compound Interest Loop



#I created this variable to have the month number start at one as we do not have any months that are zero in our calender.
iMonthNumber = 1

# The following while look code block first starts fresh with having the original deposit variable created with a value of zero. 
# Then while the variable is less than or equal to zero, I wrote a try/except block for input validation to determine that 
# intertwines with an if statement to validate the input being a letter or negative number. I used this try/if/except concept 
# for the rest of my input variables.
fOriginalDeposit = 0
while fOriginalDeposit <= 0:
    try:
        fOriginalDeposit = float(input("What is the Original Deposit (positive value):"))
        if fOriginalDeposit <= 0:
            print("Input must be a positive numeric value")
    except ValueError:
        print("Input must be a positive numeric value")

#Once again creating a variable and setting it to zero. Then a try/if/except for input validation. As with all the other try/if/except's, 
# if the input if not valid it will continue to ask for a correct input. 
fInterestRate = 0
while fInterestRate <= 0:
    try:
        fInterestRate = float(input("What is the Interest Rate (positive value):"))
        if fInterestRate <= 0:
            print("Input must be a positive numeric value")
    except ValueError:
        print("Input must be a positive numeric value")

#Same concept with variable and try/if/except block
fNumberOfMonths = 0
while fNumberOfMonths <= 0:
    try:
        fNumberOfMonths = int(input("What is the Number of Months (positive value):"))
        if fNumberOfMonths <= 0:
            print("Input must be a positive numeric value")
    except ValueError:
        print("Input must be a positive numeric value")

#This time I did not create the variable for the goal amount and set it to zero because when I tried that, it did not ask for 
# the goal amount, so I decided to ask for the input first and save it as a variable.
fGoalAmount = float(input("What is the Goal Amount (can enter 0 but not negative) ):"))
while fGoalAmount < 0:
    try:
        fGoalAmount = float(input("What is the Goal Amount (can enter 0 but not negative) ):"))
        if fGoalAmount < 0:
            print("Input must be 0 or greater")
    except ValueError:
        print("Input must be 0 or greater") 

#In the below code, I created the formula by storing part of the formula into one variable (fMonthlyInterestRateOne), then calculating it by 
# taking the interest rate divided by 100. This will return a decimal value. Then I created a second variable 
# (fMonthlyInterestRateTwo) which takes the decimal from the first variable and divides it by 12 to get the monthly interest 
# rate as a decimal value. I find splitting formula's up is easier for me to write and understand, even if it makes slightly 
# more code.
fMonthlyInterestRateOne = fInterestRate / 100
fMonthlyInterestRateTwo = fMonthlyInterestRateOne / 12

#After creating the monthly interest rate, I made a for loop to loop through the number of months is should take. The 
# monthly interest is calculated along with the number of month's that are being counted, plus the account balance 
# with the monthly interest rate. Creating a new balance/deposit variable helped differentiate between the two.
fAccountBal = fOriginalDeposit
for iMonthItTakes in range(iMonthNumber, fNumberOfMonths + 1):
    fMonthlyInterest = fAccountBal * fMonthlyInterestRateTwo
    fAccountBal += fMonthlyInterest
    print("Month", iMonthItTakes, '\t', "Account Balance is: $", format(fAccountBal,'.2f'))

#For the block below, I created another balance variable to differentiate from the first one, then set the varible for 
# the amount of months it would take to reach the goal amount. The while loop then loops through the months while the account 
# balance is less than the goal amount and then prints the amount of months it would take.
fAccountBalTwo = fOriginalDeposit
iGoalAmountMonths = 0
while fAccountBalTwo < fGoalAmount:
        fMonthlyInterest = fAccountBalTwo * fMonthlyInterestRateTwo
        fAccountBalTwo += fMonthlyInterest
        iGoalAmountMonths += 1

print("It will take:", iGoalAmountMonths, "months to reach the goal of: $", format(fGoalAmount,'.2f'))