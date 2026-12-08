# Give Your Code a Face

## Project Information

**Name:** Mohammed Nadra
**Cohort:** B

**Brief:** Grade Checker

## About the Project

My project is a Grade Checker that allows a student to enter their scores for three courses. It gives each course a letter grade and shows whether the student passed or failed. It also calculates the average of the three scores and gives an overall result.

## How to Run the Python Program

To run the program, open `main.py` in a Python editor and run it. Enter the scores for the three courses when the program asks for them. The results will then be displayed.

## Live Website

I used Lovable to turn my Python program into a website.

Website link: https://grade-glide-score-guide.lovable.app

## Testing
       
I tested my Python program and the website using the same five sets of scores to see if they gave the same results.

| Test | Scores | Python Output | Lovable Output |
|---|---|---|---|
| 1 | -5, 70, 80 | Invalid score | Invalid score |
| 2 | 50, 50, 50 | Three D grades, all Pass. Average: 50. Overall Pass. | Three D grades, all Pass. Average: 50. Overall Pass. |
| 3 | 40, 45, 30 | Three F grades, all Fail. Average: 38.33. Overall Fail. | Three F grades, all Fail. Average: 38.33. Overall Fail. |
| 4 | 101, 70, 80 | Invalid score | Invalid score |
| 5 | 80, 70, 60 | A, B and C grades, all Pass. Average: 70. Overall Pass. | A, B and C grades, all Pass. Average: 70. Overall Pass. |

Both the Python program and the website gave the expected results for all five tests.

## Reflection

**1. Which parts of your Python program can you still recognise in the app? What disappeared or changed?**

The grading rules, score validation and average calculation are still the same. What changed is how users enter their scores and see the results.

**2. Did the Python program and the app ever give different answers? How did you find out?**

No. I tested both using the same five sets of scores and got the same results.

**3. What did the AI add that you did not ask for? Was anything wrong or unnecessary?**
Lovable added a grading scale strip at the bottom that i did not ask for. It was useful because it explains the rules.

**4. Who could use this app, and what changes would you make before giving it to them?**

Students could use it to check their grades. I would add clearer instructions and make sure it handles different types of input properly.