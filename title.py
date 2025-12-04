def to_title_case(sentence):
    words = sentence.split()
    for i in range(len(words)):
        words[i] = words[i].capitalize()
    return " ".join(words)

sentence = input("Enter a sentence: ")
print(to_title_case(sentence))
