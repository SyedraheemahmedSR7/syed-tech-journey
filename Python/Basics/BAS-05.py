#Leap year checker	Given a year, determine whether it is a leap year.	2000	Leap year	1900 → Not leap year; 2024 → Leap yearLeap

checker = int (input("Pleas Enter a year Number : "))

if (checker % 4 == 0 and checker % 100 != 0) or (checker % 400 == 0) :
    print (checker , "Leap year")
else:
    print(checker , "Not a Leap year" )