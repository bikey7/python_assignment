numbers = [int(x) for x in input("Enter numbers separated by space: ").split()]

for num in numbers:
    if num > 50:
        break
    if num % 5 == 0:
        continue
    print(num)
