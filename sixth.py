text = input("Enter a string: ")

vowels = 0
consonants = 0
vowel_chars = "aeiouAEIOU"

i = 0
while i < len(text):
    c = text[i]
    
    if (c >= 'a' and c <= 'z') or (c >= 'A' and c <= 'Z'):
       
        is_vowel = False
        j = 0
        while j < len(vowel_chars):
            if c == vowel_chars[j]:
                is_vowel = True
                break
            j += 1
        if is_vowel:
            vowels += 1
        else:
            consonants += 1
    i += 1

print("Vowels:", vowels)
print("Consonants:", consonants)
