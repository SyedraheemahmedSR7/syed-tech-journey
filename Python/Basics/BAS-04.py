#Largest of three numbers	Given three integers, find the largest.	4, 11, 7	11	"-1, -5, -3 → -1; 6, 6, 2 → 6"
num1 = int (input("Please Enter a Number : "))
num2 = int (input("Please Enter a Number : "))
num3 = int (input("Please Enter a Number : "))

if num1 == num2 and num1 == num3:
    print(num1 , "all are equal ")
elif num1 >= num2 and num1 >= num3:
    print(num1 , "is the Largest Number ")
elif num2 >= num1 and num2 >= num3:
    print(num2 , "is the Largest Number ")
elif num3 >= num1 and num3 >= num2:
    print(num3 , "is the Largest Number ")
