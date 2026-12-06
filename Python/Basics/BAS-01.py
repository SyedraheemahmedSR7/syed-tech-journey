# Positive, negative or zero	Given an integer, classify it.	7	Positive	0 → Zero; -4 → Negative

num = int (input("Pleas Enter a Number : "))

if num > 0 :
    print ("Positive Number")
elif num < 0 :
    print ("negative Number")
else :
    print("Number is Zero")