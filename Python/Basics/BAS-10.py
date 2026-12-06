#Swap two values	Given two values, display them in swapped order.	12, 30	30, 12	-2, 5 → 5, -2; 7, 7 → 7, 7

num1 = int (input("Please Enter a Number 1 : "))
num2 = int (input("Please Enter a Number 2 : "))

num1 , num2 = num2 , num1

print("Number 1 " ,num1 )
print("Number 2 " ,num2 )