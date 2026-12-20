# Name: Deagan Magdalenski
# Assignment: Compound Interest
# Reflection: I liked this assignment because I forgot how to calculate compound interest and I just realized that this
#             is a great solution for a system in a project I'm working on.
#             Struggles: I didn't really have any struggles on this assignment
#             Why did you have to use () on the formula to calculate FV?
#             Without it, the order of operations would cause the final output to be an incorrect value.

#             Share exactly three things you learned on this assignment:
#             - 1. How to write a program that calculates interest over time
#             - 2. How to output years and months using decimal numbers
#             - 3.

fInvestment = float(input("Enter your investment: ")) # 1000
fRate = float(input("What is the annual interest rate percentage? ")) / 100 # 2.5
iCompounding = int(input("How many times is the interest compounded each year? ")) # 12
fTime = float(input("How many periods will the account earn interest? ")) # 2

fFutureValue = fInvestment * (1+fRate/iCompounding) ** (iCompounding * fTime)

# convert periods to years and months and display them
iYears = int(fTime)
iMonths = int(12*(fTime-iYears))
sTimespan = f"{iYears} years"
if iMonths > 0:
    sTimespan += f" and {iMonths} months"

print(f"At the end of {sTimespan}, you will have ${fFutureValue:,.2f}")
