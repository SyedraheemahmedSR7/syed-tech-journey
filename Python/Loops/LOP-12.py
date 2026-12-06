#Count multiples with exclusion	Count numbers from 1 through N divisible by 7 but not by 5.	50	6	N=7 → 1; N=0 → 0
n = int (input("Pleas Enter a Number : "))
count = 0 

for i in range (1,n+1):
    if i % 7 == 0 and i % 5 !=0:
        count+=1
print(count)