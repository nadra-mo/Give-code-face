```
PSEUDOCODE

START

    ENTER score1 as a number(float)
    ENTER score2 as a number(float)
    ENTER score3 as a number(float)
    IF score1 < 0 OR score1 > 100 OR
       score2 < 0 OR score2 > 100 OR
       score3 < 0 OR score3 > 100 THEN
        DISPLAY "Invalid score"
        STOP

    ELSE

        // Grade for Course 1
        IF score1 >= 80 THEN
            grade1 = "A"
        ELSE IF score1 >= 70 THEN
            grade1 = "B"
        ELSE IF score1 >= 60 THEN
            grade1 = "C"
        ELSE IF score1 >= 50 THEN
            grade1 = "D"
        ELSE
            grade1 = "F"

        IF grade1 = "F" THEN
            result1 = "Fail"
        ELSE
            result1 = "Pass"

        // Grade for Course 2
        IF score2 >= 80 THEN
            grade2 = "A"
        ELSE IF score2 >= 70 THEN
            grade2 = "B"
        ELSE IF score2 >= 60 THEN
            grade2 = "C"
        ELSE IF score2 >= 50 THEN
            grade2 = "D"
        ELSE
            grade2 = "F"

        IF grade2 = "F" THEN
            result2 = "Fail"
        ELSE
            result2 = "Pass"

        // Grade for Course 3
        IF score3 >= 80 THEN
            grade3 = "A"
        ELSE IF score3 >= 70 THEN
            grade3 = "B"
        ELSE IF score3 >= 60 THEN
            grade3 = "C"
        ELSE IF score3 >= 50 THEN
            grade3 = "D"
        ELSE
            grade3 = "F"

        IF grade3 = "F" THEN
            result3 = "Fail"
        ELSE
            result3 = "Pass"

        DISPLAY score1, grade1, result1
        DISPLAY score2, grade2, result2
        DISPLAY score3, grade3, result3

        // Calculate the overall average
        average = (score1 + score2 + score3) / 3

        IF average >= 50 THEN
            overall_result = "Overall Pass"
        ELSE
            overall_result = "Overall Fail"

        DISPLAY average
        DISPLAY overall_result

END
```