# Name: Deagan Magdalenski
# Assignment: Compound Interest
# Reflection: I liked this assignment because it was the one that took me the longest, probably I don't really work with
#             strings often in my own projects.
#             The things I struggled mostly were:
#               1. A lot of time was spent the num_input, I ended up rewriting it twice before deciding on the bias solution.
#               2. I wanted a way to log all types of transactions in one function and it ended up taking me a lot
#               longer then I expected because there was so many long lines, but my solution was to only use the first
#               letters to identify transactions, and it made helped speed up the process a little, and I could store the amount.
#             What did you learn this semester how did each assignment help prepare you for this project
#               Going into this class, I didn't really expect to learn much because I took a python class for a year in
#               but in this class I ended up learning about try/except, and tuples. I think the assignments prepared me
#               well for this project especially because I hadn't touched python since freshman year of high school, so
#               I didn't remember whole a lot.

ERRORS = ('numeric', 'positive', 'negative', 'greater', 'less')
OPTIONS = ('Deposit', 'Withdraw', 'Check Balance', 'Transaction History', 'Calculate Interest')
BOX_SPACE = 12 # the spacing for contents inside the box within TransactionHistory() and StringStatement()
strBoxEdgeDMM = '+'+('-'*((BOX_SPACE*2)+7))+'+'

flBalanceDMM = 0
flDepositDMM = 0
flWithdrewDMM = 0
flInterestDMM = 0
strHistoryDMM = []
fileOutput = open('DMBankStatements.txt', 'w')

def main():
    while True:
        print("Welcome to Deagan's mini banking system")
        for i in range(len(OPTIONS)+1):
            PrintOption(i)
        select = num_input('Choose an option on the menu (1-6): ', 'int', 1, 6)
        match select:
            case 1 | 2: AttemptTransaction(OPTIONS[select-1])  # using OPTIONS because Deposit and Withdraw are stored in indexes 0 and 1
            case 3: CheckBalance()
            case 4: TransactionHistory( True )
            case 5: ApplyInterest()
            case 6: ProduceStatements()
        print()

def PrintOption( num:int ):
    text = OPTIONS[num] if num < len(OPTIONS) else 'Exit'
    print(num+1, ') -', text)

# builds error messages
def error_msg( id:int ):
    if id > len(ERRORS):
        return f"ERRORS[{id}] is out of index range"
    start = 'Input must be'
    match id:
        case 0 | 1 | 2:
            return f"{start} a {ERRORS[id]} value"
        case 3 | 4:
            return f"{start} {ERRORS[id]} than"
        case _:
            return "this line shouldn't be reached, something isn't right"

# bias = determines if you can input values that are positive (1), negative (-1), or both (0)
# limit = how high of a value you can use relative to bias. If zero, then there is no limit
def num_input( prompt:str="", type:str='float', bias:int=0, limit:float=0 ):
    flint = int if type == 'int' else float
    while True:
        try:
            val = flint(input(prompt))
        except ValueError:
            print(error_msg(0))
            continue
        # if the value isn't relative to the bias, throw an error message and return 0
        if bias > 0 > val:
            print(error_msg(1))
        elif bias < 0 < val:
            print(error_msg(2))
        elif 0 < limit < abs(val):
            print(f"Input must range between {(1 if bias == 1 else -limit)} and {(-1 if bias == -1 else limit)}")
        else:
            return val

def output(file, string: str, printOnly:bool=False ): # write a line to both console and file
    print(string)
    if not printOnly: file.write(f"{string}\n")

# checks if the type of transaction is valid
def AttemptTransaction( action:str ):
    act = action[0] # only the first letter is needed to figure out of the transaction type
    if act == 'D' or 'W':
        while True:
            amt = num_input(f"Enter {action} amount (>0): $", 'float', 1, 0)
            if amt > 0:
                Transact(amt, act)
            break
    else: print('Transaction does not have a valid type.')

# processes and logs the transactions
def Transact( amount:int=0, type:str='' ):
    global flBalanceDMM, flDepositDMM, flInterestDMM, flWithdrewDMM
    fail = False
    if type[0] in {'D', 'W', 'I'}: act = type[0]
    match act:
        case 'D': flDepositDMM += amount
        case 'W':
            # check if there is enough money to withdraw
            if amount <= flBalanceDMM:
                amount = -amount
                flWithdrewDMM += amount
            else: fail = True
        case 'I': flInterestDMM += amount
    if not fail:
        flBalanceDMM += amount
        strHistoryDMM.insert(0, f"{act}{amount}")
        print(f"Transaction successful! Your new balance is: ${flBalanceDMM:.2f}")
    else: print(f"Transaction failed due to insufficient funds.")

def Deposit(): # keeping in case AttepmtTransaction() isn't accepted for final submission
    global flBalanceDMM, flDepositDMM, strHistoryDMM
    while True:
        amt = num_input('Enter deposit amount: $', 'float', 1, 0)
        if amt > 0:
            flDepositDMM += amt
            flBalanceDMM += amt
            strHistoryDMM.insert(0, f"W{amt}")
            print(f"Deposit successful! Your new balance is: ${flBalanceDMM:.2f}")
            return

def Withdraw(): # same reason as line 96
    global flBalanceDMM, flWithdrewDMM, strHistoryDMM
    while True:
        amt = num_input('Enter withdrawal amount: $', 'float', 1, 0)
        if 0 < amt <= flBalanceDMM:
            flWithdrewDMM += amt
            flBalanceDMM -= amt
            strHistoryDMM.insert(0, f"W{amt}")
            print(f"Withdrawal successful! Your new balance is: ${flBalanceDMM:.2f}")
            return
        else:
            print(f"Withdrawal failed due to insufficient funds.")
            return

def CheckBalance():
    print(f"Your current balance is: ${flBalanceDMM:.2f}")

def TransactionHistory( toFile:bool=False):
    global BOX_SPACE
    output(fileOutput, strBoxEdgeDMM, toFile)
    output(fileOutput, StringStatement("TOTALS"), toFile)
    output(fileOutput, StringStatement("D", flDepositDMM ), toFile)
    output(fileOutput, StringStatement("W", flWithdrewDMM ), toFile)
    output(fileOutput, StringStatement("I", flInterestDMM ), toFile)
    output(fileOutput, strBoxEdgeDMM, toFile)

def ApplyInterest():
    global flBalanceDMM, flInterestDMM, strHistoryDMM
    if flBalanceDMM <= 0:
        print('Balance must be above $0.')
        return
    rate = num_input('Enter interest rate: ', 'float', 1, 100)
    if rate <= 0:
        print('Interest rate must be above 0%')
        return
    interest = flBalanceDMM * (rate/100/12)
    flInterestDMM += interest
    flBalanceDMM += interest;
    strHistoryDMM.insert(0, f"I{interest}")
    print(f"Applied ${interest:.2f} of interest! Your new balance is: ${flInterestDMM:.2f}")

# creates a string with two walls
def StringStatement( type:str="", amount:float=0 ):
    match type:
        case 'D': act = 'Deposited'
        case 'W': act = 'Withdrew '
        case 'I': act = 'Interest '
        case _: return f"| {type:<{(BOX_SPACE*2)+5}} |"


    actString = f"{act:<{BOX_SPACE}}"
    amtString = f"$ {amount:{BOX_SPACE}.2f}"
    return f"| {actString} : {amtString} |"

def ProduceStatements():
    TransactionHistory( False )
    output(fileOutput, StringStatement("TRANSACTIONS"))
    for entry in strHistoryDMM:
        output(fileOutput, StringStatement(entry[0], float(entry[1:])))
    output(fileOutput, strBoxEdgeDMM)
    output(fileOutput, f"Total Transactions: {len(strHistoryDMM)}")
    output(fileOutput, f"Final Balance: {flBalanceDMM:.2f}")
    fileOutput.close()
    raise SystemExit

main()