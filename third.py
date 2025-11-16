# Ask for a word and starting index
word = input("Enter a word: ")
start_index = int(input("Enter starting index: "))

# Extract substring manually
substring = ''
i = start_index
while i < len(word):
    substring += word[i]
    i += 1

print('Substring from index', start_index, ': "' + substring + '"')
