#Multiplication table	Print the multiplication table of a given number from 1 to 10.	6	6, 12, 18, 24, 30, 36, 42, 48, 54, 60	N=0 → ten zeroes; N=-2 → -2 through -20
n = int (input("Pleas Enter a Number : "))

for i in range (1,11):
    print(f"{n} X {i} = {i*n}")