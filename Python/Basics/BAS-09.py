# Vowel or consonant	Given one English alphabet letter, classify it. Handle non-letters separately.	e	Vowel	Z → Consonant; 4 → Not an alphabet letter


s = input("Enter one character: ")
if len(s) == 1:
    if s in "aeiouAEIOU":
        print("Vowel")
    elif ("a" <= s <= "z") or ("A" <= s <= "Z"):
        print("Consonant")
    else:
        print("Not an alphabet letter")
else:
    print("Please enter only one character")
