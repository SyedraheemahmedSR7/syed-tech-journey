#Count digits	Count the number of digits in an integer, ignoring its sign.	-5021	4	0 → 1; 8 → 1

n = int (input("Pleas Enter a Number : "))
temp = n
count = 0 

if temp < 0:
    temp = temp * -1

while temp > 0 :
    temp //= 10
    count+=1

print(count)