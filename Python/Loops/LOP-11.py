#Prime number check	Determine whether an integer is prime.	29	Prime	1 → Not prime; 2 → Prime; 0 → Not prime

n = int (input("Pleas Enter a Number : "))

flag = 0
if n > 1 :
    for i in range (2,n):
        if n % i == 0 :
            flag+=1
            break
    
    if flag ==0:
        print ("prime Number")
    else :
        print ("Not prime Number")
else:
    print("Not prime Number")