#Sum of digits	Find the sum of the digits of an integer, ignoring its sign.	482	14	0 → 0; -109 → 10

n = int (input("Pleas Enter a Number : "))
temp = n
count = 0 

if temp < 0:
    temp = temp * -1


while temp > 0 :
    ld = temp % 10
    count += ld
    temp //=10

print(count)

