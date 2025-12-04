password = input("Enter a password: ")
letters = False
digits = False
special = False

for ch in password:
    if ch.isalpha():
        letters = True
    elif ch.isdigit():
        digits = True
    elif ch in "@#$%&":
        special = True

if len(password) < 6 or (letters and not digits and not special):
    print("Password Strength: Weak")
elif len(password) >= 8 and letters and digits and special:
    print("Password Strength: Strong")
else:
    print("Password Strength: Moderate")
