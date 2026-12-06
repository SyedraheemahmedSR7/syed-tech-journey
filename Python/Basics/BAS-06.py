#Divisibility check	Given a number and divisor, determine whether it is divisible without a remainder.	21, 7	Divisible	20, 7 → Not divisible; 0, 5 → Divisible

num = int (input("Pleas Enter a  Number : "))
checker = int (input("Pleas Enter a  Number : "))

if num % checker == 0 :
    print ("Divisible")
else:
    print("Not divisible")