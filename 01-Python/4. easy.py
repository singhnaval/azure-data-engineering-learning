# Step 3: Easy decisions
# 19. Take text = "madam" and print whether it reads the same forwards and backwards (slicing is fine here).
text = "madam"
print(text==text[::-1])
# 20. Check whether "12345" contains only digits (isdigit()).
print("12345".isdigit())
# 21. Check whether "hello" contains only letters (isalpha()).
print("hello".isalpha())
# 22. Count the vowels in "education". Only real letters here, no spaces or symbols.
text="education"
vowels=0
for char in text:
    if char in ['a','e','i','o','u']:
        vowels+=1

print(vowels)
# 23. Print whether a word is longer than 5 characters.
print(len(text)>5)
# 24. Take two words and print which one is longer.
word1="hello"
word2="hello world"
print(word1 if len(word1)>len(word2) else word2 if len(word1)<len(word2) else "same length" )