#Sum from 1 to N	Calculate the sum of all integers from 1 through N.	5	15	N=1 → 1; N=0 → 0
n = int (input("Pleas Enter a Number : "))
count = 0 

for i in range (1,n+1):
    count += i

print(count)