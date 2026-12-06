# Even or odd	Given an integer, determine whether it is even or odd.	18	Even	0 → Even; -7 → Odd

num = int (input ("Please Enter a Number : "))

if num % 2 ==0 and num > 0 or num == 0:
    print ("Even Number")
else:
    print("Odd Number")
