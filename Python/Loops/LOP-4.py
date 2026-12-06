#Count even numbers	Count even integers from 1 through N.	10	5	N=1 → 0; N=0 → 0
n = int (input("Pleas Enter a Number : "))
count = 0 

for i in range (1,n+1):
    if i % 2 == 0:
        count+=1

print(count)