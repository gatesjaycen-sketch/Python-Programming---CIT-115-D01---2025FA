# prompt for person's name
strName = input("Enter the person's name: ")

# prompt for 4 test scores
intTest1 = int(input("Enter Test Score 1: "))
intTest2 = int(input("Enter Test Score 2: "))
intTest3 = int(input("Enter Test Score 3: "))
intTest4 = int(input("Enter Test Score 4: "))

# prompt for Drop Lowest Grade choice
strDropLowest = input("Drop the Lowest Grade? (Y/N): ").upper()

# make sure all test scores are greater than zero
if intTest1 < 0 or intTest2 < 0 or intTest3 < 0 or intTest4 < 0:
    print("Test scores must be greater than 0.")
    raise SystemExit

# drop Lowest input
if strDropLowest not in ("Y", "N"):
    print("Enter Y or N to Drop the Lowest Grade.")
    raise SystemExit

if strDropLowest == "Y":
    # determine the lowest score using if/elif logic
    if intTest1 <= intTest2 and intTest1 <= intTest3 and intTest1 <= intTest4:
        fltAverage = (intTest2 + intTest3 + intTest4) / 3.0
    elif intTest2 <= intTest1 and intTest2 <= intTest3 and intTest2 <= intTest4:
        fltAverage = (intTest1 + intTest3 + intTest4) / 3.0
    elif intTest3 <= intTest1 and intTest3 <= intTest2 and intTest3 <= intTest4:
        fltAverage = (intTest1 + intTest2 + intTest4) / 3.0
    else:
        fltAverage = (intTest1 + intTest2 + intTest3) / 3.0
else:
    #average all 4 test scores
    fltAverage = (intTest1 + intTest2 + intTest3 + intTest4) / 4.0

# figure out the letter grade
if fltAverage >= 97.0:
    strGrade = "A+"
elif fltAverage >= 94.0:
    strGrade = "A"
elif fltAverage >= 90.0:
    strGrade = "A-"
elif fltAverage >= 87.0:
    strGrade = "B+"
elif fltAverage >= 84.0:
    strGrade = "B"
elif fltAverage >= 80.0:
    strGrade = "B-"
elif fltAverage >= 77.0:
    strGrade = "C+"
elif fltAverage >= 74.0:
    strGrade = "C"
elif fltAverage >= 70.0:
    strGrade = "C-"
elif fltAverage >= 67.0:
    strGrade = "D+"
elif fltAverage >= 64.0:
    strGrade = "D"
elif fltAverage >= 60.0:
    strGrade = "D-"
else:
    strGrade = "F"

# Output Results 
print("Name:", strName, "test average is: {:.1f}".format(fltAverage))
print("Letter Grade for the test is: ",strGrade)