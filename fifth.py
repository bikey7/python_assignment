text = input("Enter a string: ")

lower_text = ''
for c in text:
    if c >= 'A' and c <= 'Z':
        lower_text += chr(ord(c) + 32)
    else:
        lower_text += c

freq = []
for c in lower_text:
    if (c >= 'a' and c <= 'z'):  
        found = False
        for pair in freq:
            if pair[0] == c:
                pair[1] += 1
                found = True
                break
        if not found:
            freq.append([c, 1])

for pair in freq:
    print(pair[0], "→", pair[1])
