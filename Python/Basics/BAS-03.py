#Largest of two numbers	Given two integers, print the larger one; if equal, report equality.8, 8Both are equal	"3, 9 → 9;-2, -8 → -2"

num1 = int (input("Pleas Enter a Number : "))
num2 = int (input("Pleas Enter a Number : "))


if num1 > num2 :
    print(num1 , "is Largest Number")

elif num2 > num1:
    print(num2 , "is Largest Number")
else:
    print(num2 , "Both are equal")
