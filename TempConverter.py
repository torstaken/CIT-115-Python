# Name: Deagan Magdalenski
# Assignment: Planetary Weights
# Reflection: I really liked this assignment since it is related to space and it also taught me more about formatting.
#             Struggles: I didn't have any struggles.

#             Explain how the if/else and if/elif/else and how they differ. Which one did you code for the assignment?
#             If and else allow for the choice of one of two branches of code depending if the conditions are met (if)
#             or not (else). Elif allows for an extra branch(es) of code between if and else that is chosen if it
#             doesn't meet the if conditions but meets whatever conditions are set for elif.

#             Share exactly three things you learned on this assignment:
#             - 1. How to convert temperature units between Fahrenheit and Celsius
#             - 2. How to use if, elif, and else
#             - 3. I didn't learn anything else

print("Deagan's Temperature Converter:")
fTempDMM = float(input("Enter a temperature value: "))
sMeasurementDMM = input("Enter the type of measurement (F or C): ")

if  sMeasurementDMM == "F" or sMeasurementDMM == "f" :
    if fTempDMM > 212:
        print("Temp cannot be greater than 212")
    else:
        print(f"The Celsius equivalent is: {(5/9) * (fTempDMM-32):.1f}")
elif  sMeasurementDMM == "C" or sMeasurementDMM == "c" :
    if fTempDMM > 100:
        print("Temp cannot be greater than 100")
    else:
        print(f"The Fahrenheit equivalent is: {((9/5) * fTempDMM)+32:.1f}")
else:
    print("Only Fahrenheit and Celsius conversions are supported")