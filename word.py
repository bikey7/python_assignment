words = input("Enter words separated by space: ").split()
freq = {}
for word in words:
    word_lower = word.lower()
    if word_lower in freq:
        freq[word_lower] += 1
    else:
        freq[word_lower] = 1
print(freq)
