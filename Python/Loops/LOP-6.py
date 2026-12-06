#Factorial	Calculate N factorial for a non-negative integer.	5	120

n = int (input("Pleas Enter a Number : "))
fact = 1

for i in range (1,n+1):
    fact*=i

print(fact)