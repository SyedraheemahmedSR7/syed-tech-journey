#Character type	Given one character, classify it as uppercase letter, lowercase letter, digit or other.	G	Uppercase letter	m → Lowercase letter; 8 → Digit; # → Other
s = input("Please Enter input: ")

if len(s) == 1:
    if "A" <= s <= "Z":
        print("Uppercase letter")
    elif "a" <= s <= "z":
        print("Lowercase letter")
    elif "0" <= s <= "9":
        print("Digit")
    else:
        print("Other")
else:
    print("Please enter only one character")