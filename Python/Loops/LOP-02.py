#Print N to 1	Print integers in descending order from N to 1.	4	4 3 2 1	N=1 → 1; N=0 → No numbers

n = int (input("Pleas Enter a Number : "))

for i in range (n,0,-1):
    print(i)