import math
# Name: Deagan Magdalenski
# Assignment: Compound Interest
# Reflection: I liked this assignment because now I can use functions for future assignments.
#             I struggled mostly with trying to get fl_input to recognize an empty input as invalid.

#             Explain what a function is and how to code and use one:
#             - Functions allow the user to create and use a single snippet of code that can be reused without having to
#             type it out multiple times. They can also hold multiple properties which allow the result to differ by
#             changing the inputs without having to write the code again in a slightly different way.

#             Share 2 reasons why you should code functions:
#             - 1. They increase the readability of code since it separates code into their own sections which can be
#             reused, and the of the name of the function alone can help someone have a better understanding of what the
#             code does.
#             - 2. Using functions can reduce the amount of code used in a project when the function is used multiple times.

# Constants
ERR_MSG = "Input must have positive and numeric value"
CT_TAX = 0.06
MA_TAX = 0.0625
ME_TAX = 0.085
RI_TAX = 0.07
VT_TAX = 0.06
USE_DEFAULTS = False # automatically use the preset values below

# Variables
flSqFeetDMM = 550.0
flGallonPriceDMM = 26.75
flGallonFeetDMM = 112.0
flHoursDMM = 8.0
flChargeDMM = 35.0
strStateDMM = "MA"

# Functions
def main():
    global flSqFeetDMM, flGallonPriceDMM, flGallonFeetDMM, flHoursDMM, flChargeDMM, strStateDMM
    fileOutput = open("PaintJobOutput.txt", "w")
    if not USE_DEFAULTS:
        flSqFeetDMM = fl_input("Enter wall space in square feet: ")
        flGallonPriceDMM = fl_input("Enter paint price per gallon: ")
        flGallonFeetDMM = fl_input("Enter feet per gallon: ")
        flHoursDMM = fl_input("Enter labor hours per gallon: ")
        flChargeDMM = fl_input("Enter charge per hour: ")
        strStateDMM = input("State job is in: ")

    output(fileOutput, f"Gallons of paint: {getPaintGallons()}")
    output(fileOutput, f"Hours of Labor: {getLaborHours()}")
    output(fileOutput, f"Paint Charges: ${getPaintCost():.2f}")
    output(fileOutput, f"Labor Charges: ${getLaborCost():.2f}")
    output(fileOutput, f"Tax: ${getSalesTax(strStateDMM):.2f}")
    output(fileOutput, f"Total cost: ${getTotalCost():.2f}")
    fileOutput.close()

def fl_input( prompt: str ):
    value = 0;
    while value <= 0:
        try:
            value = float(input(prompt))
        except ValueError:
            print(ERR_MSG)
            continue
        if value <= 0:
            print(ERR_MSG)
    return value

def getPaintGallons():
    return math.ceil(flSqFeetDMM / flGallonFeetDMM)

def getLaborHours():
    return flHoursDMM * getPaintGallons()

def getLaborCost():
    return flChargeDMM * getLaborHours()

def getPaintCost():
    return flGallonPriceDMM * getPaintGallons()

def getSalesTax( state: str ):
    cost = getPaintCost() + getLaborCost()
    match state:
        case "CT":
            return cost * CT_TAX
        case "MA":
            return cost * MA_TAX
        case "ME":
            return cost * ME_TAX
        case "RI":
            return cost * RI_TAX
        case "VT":
            return cost * VT_TAX
        case _:
            return 0

def getTotalCost():
    return getPaintCost() + getLaborCost() + getSalesTax(strStateDMM)

def output(file, string: str ): # write a line to both console and file
    print(string)
    file.write(f"{string}\n")

main()