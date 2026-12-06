#Palindrome number	Determine whether an integer reads the same forward and backward.	1221	Palindrome	-121 → Not palindrome; 0 → Palindrome

n = int (input("Pleas Enter a Number : "))
temp = n

pal = 0

while temp > 0 :
    ld = temp % 10 
    pal = (pal *10)+ld
    temp//=10

if pal == n:
    print("Palindrome")
else:
    print("Not a Palindrome")