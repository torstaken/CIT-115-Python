# Name: Deagan Magdalenski
# Assignment: Compound Interest
# Reflection:
#             Struggles: I struggled mostly when it came to creating the loop that asks each question and then checks
#             the validity of the input given.
#             Q1: The difference between while and for loops is, while loops repeat until a condition is met. For loops
#             repeat a specified amount of times.
#             Q2&3: I used 2 while loops. The first loops over each question, checks grabs the input and checks if it's
#             valid. The other loops over each month, only the ones that the user wants to track and then tells how many
#             month it will take to reach the intended goal.

#             Share exactly three things you learned on this assignment:
#             - 1. How to utilize try and except
#             - 2. Calculating and tracking compounding interest for each month before reaching the goal
#             - 3.

LOOPS = 4
iLoopDMM = 0

fDepositDMM = 0
fRateDMM = 0
iMonthsDMM = 0
fGoalDMM = 0

fValueDMM = 0 # first used to track inupts, then used to track the current months value

while iLoopDMM < LOOPS:
    try:
        if iLoopDMM == 0:
            fDepositDMM = float(input("Enter your deposit amount: "))  # 1000
            fValueDMM = fDepositDMM
        elif iLoopDMM == 1:
            fRateDMM = float(input("What is the monthly interest rate: ")) / 100 / 12  # 4.5
            fValueDMM = fRateDMM
        elif iLoopDMM == 2:
            iMonthsDMM = int(input("How many months: "))  # 12
            fValueDMM = iMonthsDMM
        else:
            fGoalDMM = float(input("What is your goal amount: "))  # 1200
            fValueDMM = fGoalDMM

        if fValueDMM < 0 and iLoopDMM == 3:
            print('Input must be a positive value.')
            continue
        elif fValueDMM <= 0:
            print('Input must be a positive value above zero.')
            continue
    except ValueError:
        print('Input must be a numeric value.')
        continue
    iLoopDMM += 1

fValueDMM = 0
iCurrentMonthDMM = 0

while fValueDMM < fGoalDMM:
    iCurrentMonthDMM += 1
    fValueDMM = fDepositDMM * (1 + fRateDMM) ** iCurrentMonthDMM
    if iCurrentMonthDMM <= iMonthsDMM:
        print(f"Month {iCurrentMonthDMM} Account Balance is: ${fValueDMM:,.2f}")

print(f"It will take {iCurrentMonthDMM} months to reach the goal of ${fGoalDMM:,.2f}")
