text = input("Enter a string: ").lower()
freq = {}
for ch in text:
    if ch.isalpha():
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1
for key in freq:
    print(key, "→", freq[key])
