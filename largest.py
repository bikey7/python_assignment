def largest_word(sentence):
    words = sentence.split()
    max_word = words[0]
    for word in words:
        if len(word) > len(max_word):
            max_word = word
    return max_word

sentence = input("Enter a sentence: ")
print(largest_word(sentence))
