password = input("Enter a password: ")

has_letter = False
has_number = False
has_special = False
length = 0

special_chars = "@#$%&"


for c in password:
    length += 1
    if (c >= 'a' and c <= 'z') or (c >= 'A' and c <= 'Z'):
        has_letter = True
    elif c >= '0' and c <= '9':
        has_number = True
    elif c in special_chars:
        has_special = True


if length < 6 or (has_letter and not has_number and not has_special):
    strength = "Weak"
elif length >= 6 and has_letter and has_number and not has_special:
    strength = "Moderate"
elif length >= 8 and has_letter and has_number and has_special:
    strength = "Strong"
else:
    strength = "Moderate"

print("Password strength:", strength)
