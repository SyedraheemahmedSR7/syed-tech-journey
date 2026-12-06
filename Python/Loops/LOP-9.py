#Reverse a number	Reverse the digits of an integer while preserving the sign.	1204	4021	0 → 0; -350 → -53

n = int (input("Pleas Enter a Number : "))
temp = n
rev = 0

while temp> 0 :
    ld = temp % 10 
    rev = (rev * 10 )+ld
    temp //=10

print(rev)