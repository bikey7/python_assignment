words = input("Enter words separated by space: ").split()
freq = {}
for word in words:
    if words.count(word) > 1:
        freq[word] = words.count(word)
print(freq)
