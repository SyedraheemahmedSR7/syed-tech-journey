#Simple calculator	Given two numbers and an operator (+, -, *, /), calculate the result. Handle division by zero.	12, 4, /	3	9, 0, / → Cannot divide by zero; 5, 2, * → 10

num1 = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /): ")
num2 = float(input("Enter second number: "))

match operator:
    case "+":
        print(f"Result: {num1 + num2}")
    case "-":
        print(f"Result: {num1 - num2}")
    case "*":
        print(f"Result: {num1 * num2}")
    case "/" if num2 != 0:
        print(f"Result: {num1 / num2}")
    case "/":
        print("Error: Cannot divide by zero.")
    case _:
        print("Error: Invalid operator.")

