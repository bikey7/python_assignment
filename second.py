full_name = input("Enter your full name: ")

name_parts = full_name.split()

initials = name_parts[0][0] + "." + name_parts[-1][0]

print(f"Your initials are: {initials.upper()}")
