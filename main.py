
# Ask the user for the score of each course and convert it to a number
score1=float(input("enter the score for course 1: "))
score2=float(input("enter the score for course 2: "))
score3= float(input("enter the score for course 3: "))
# Check that every score is between 0 and 100
if (score1 < 0 or score1 > 100 or
    score2 < 0 or score2 > 100 or
    score3 < 0 or score3 > 100):
    print("Invalid score")
else:
    # Course 1: work out the letter grade, then pass or fail
    if score1 >= 80:
        grade1 = "A"
    elif score1 >= 70:
        grade1 = "B"
    elif score1 >= 60:
        grade1 = "C"
    elif score1 >= 50:
        grade1 = "D"
    else:
        grade1 = "F"
    if grade1 == "F":
        result1 = "Fail"
    else:
        result1 = "Pass"
    print(score1, grade1, result1)
    # Course 2: work out the letter grade, then pass or fail
    if score2 >= 80:
        grade2 = "A"
    elif score2 >= 70:
        grade2 = "B"
    elif score2 >= 60:
        grade2 = "C"
    elif score2 >= 50:
        grade2 = "D"
    else:
        grade2 = "F"
    if grade2 == "F":
        result2 = "Fail"
    else:
        result2 = "Pass"
    print(score2, grade2, result2)
    # Course 3: work out the letter grade, then pass or fail
    if score3 >= 80:
        grade3 = "A"
    elif score3 >= 70:
        grade3 = "B"
    elif score3 >= 60:
        grade3 = "C"
    elif score3 >= 50:
        grade3 = "D"
    else:
        grade3 = "F"
    if grade3 == "F":
        result3 = "Fail"
    else:
        result3 = "Pass"
    print(score3, grade3, result3)
    # Work out the average of the three scores
    average = (score1 + score2 + score3) / 3
    print("Average:", average)
    # Overall verdict: pass if the average is 50 or more
    if average >= 50:
        overall_result = "Overall Pass"
    else:
        overall_result = "Overall Fail"
    print(overall_result)

