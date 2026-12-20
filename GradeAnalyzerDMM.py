# Name: Deagan Magdalenski
# Assignment: Planetary Weights
# Reflection:
#             Struggles:
#             I struggled slightly with getting the lowest value of the test scores.

#             Share how you figured out to drop the lowest grade and how many if statements:
#             I set the default lowest value to the first score, then I used 3 if statements to compare fLowestDMM to
#             the next score. If there is a lower number than current "lowest" number then fLowestDMM will be switched
#             to the lower test score.

#             Share exactly three things you learned on this assignment:
#             - 1. How to stop a program early.
#             - 2. Getting the lowest value between multiple values using only if statements.
#             - 3. Calculating a letter grade using the test score.

sNameDMM = input("What is your name? ")
fScore1DMM, fScore2DMM = float(input("Test 1 Score: ")), float(input("Test 2 Score: "))
fScore3DMM, fScore4DMM = float(input("Test 3 Score: ")), float(input("Test 4 Score: "))

bDropDMM = input("Is the lowest grade being dropped? Y or N: ")
fSumDMM = (fScore1DMM + fScore2DMM + fScore3DMM + fScore4DMM)
fLowestDMM = fScore1DMM;

if bDropDMM == "Y" or bDropDMM == "y":
    if fLowestDMM > fScore2DMM:
        fLowestDMM = fScore2DMM
    if fLowestDMM > fScore3DMM:
        fLowestDMM = fScore3DMM
    if fLowestDMM > fScore4DMM:
        fLowestDMM = fScore4DMM
    fAverageDMM = (fSumDMM-fLowestDMM)/3
elif bDropDMM == "N" or bDropDMM == "n":
    fAverageDMM = fSumDMM / 4
else:
    print("You can only enter Y or N")
    exit()

if fAverageDMM >= 97.0:
    sGradeDMM = "A+"
elif fAverageDMM >= 94.0:
    sGradeDMM = "A"
elif fAverageDMM >= 90.0:
    sGradeDMM = "A-"
elif fAverageDMM >= 87.0:
    sGradeDMM = "B+"
elif fAverageDMM >= 84.0:
    sGradeDMM = "B"
elif fAverageDMM >= 80.0:
    sGradeDMM = "B-"
elif fAverageDMM >= 77.0:
    sGradeDMM = "C+"
elif fAverageDMM >= 74.0:
    sGradeDMM = "C"
elif fAverageDMM >= 70.0:
    sGradeDMM = "C-"
elif fAverageDMM >= 67.0:
    sGradeDMM = "D+"
elif fAverageDMM >= 64.0:
    sGradeDMM = "D"
elif fAverageDMM >= 60.0:
    sGradeDMM = "D-"
else:
    sGradeDMM = "F"

print(f"{sNameDMM}'s test average is {fAverageDMM:.1f} with a(n) {sGradeDMM}")