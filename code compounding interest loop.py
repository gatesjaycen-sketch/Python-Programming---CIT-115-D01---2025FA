# Function to get a validated positive float (except goal)
def get_positive_float(prompt):
    while True:
        try:
            fltValue = float(input(prompt))
            if fltValue <= 0:
                print("ERROR: Value must be greater than 0.\n")
            else:
                return fltValue
        except ValueError:
            print("ERROR: Please enter a numeric value.\n")


# Function to get a validated non-negative float (goal)
def get_non_negative_float(prompt):
    while True:
        try:
            fltValue = float(input(prompt))
            if fltValue < 0:
                print("ERROR: Goal cannot be negative.\n")
            else:
                return fltValue
        except ValueError:
            print("ERROR: Please enter a numeric value.\n")

# Input with Validation

fltDeposit = get_positive_float("what is the initial deposit: ")
fltInterestPct = get_positive_float("what is the annual interest rate (percent): ")
intMonths = int(get_positive_float("what is the number of months to display: "))
fltGoal = get_non_negative_float("what is the goal amount (0 allowed no negative): ")

# Convert interest to monthly decimal rate

fltInterestRateAnnual = fltInterestPct / 100
fltMonthlyRate = fltInterestRateAnnual / 12

# Loop to compound for given number of months

fltBalance = fltDeposit  # starting balance

for intMonth in range(1, intMonths + 1):
    fltInterestForMonth = fltBalance * fltMonthlyRate
    fltBalance += fltInterestForMonth

Balance = [{"month","Balance",0}]

while True:
    for entry in Balance:
        print(f"Month: {entry['month']} Account Balance is: {entry['Balance']:.2f}")

# If goal is 0, user doesn't want output
if fltGoal > 0:
    fltPredictedBalance = fltDeposit
    intGoalMonths = 0

    while fltPredictedBalance < fltGoal:
        fltPredictedBalance += fltPredictedBalance * fltMonthlyRate
        intGoalMonths += 1

    print(f"It will take: {intGoalMonths:,} months to reach your goal of "
          f"${fltGoal:,.2f}.")
else:
    print("\n(No goal prediction requested.)")