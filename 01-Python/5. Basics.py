# 1. Reverse a string without using [::-1] or reversed().
text="  Python is fun   "
for char in range(text):

# 2. Count the vowels and consonants in a string.
text="  Python is fun   "
vowels=0
consonants=0
text=text.replace(" ","")
for char in text.lower():
    if char in ['a','e','i','o','u']:
        vowels+=1
    else:
        consonants+=1
print(f'vowels: {vowels} and consonants: {consonants}')
# 3. Check whether a string is a palindrome, ignoring case and spaces.
text="  naval lavan  "
text=text.replace(" ","").lower()
print('palindrome' if text == text[::-1] else 'not palindrome')
# 4. Convert a string to title case without .title().
text="  Python is fun   "
result=""
clean=text.strip().split(" ")
for word in clean:
    word=word[0].upper()+word[1:].lower()
    newword+="".join(word)+" "
print(newword.rstrip())
# 5. Remove all whitespace from a string, then remove only the leading and trailing whitespace.
text="  Python is fun   "
print(text.replace(" ","")) # remove all whitespaces
print(text.strip()) # remove only the leading and trailing whitespaces

# 6. Count how many times each character appears in a string.
text="Python is fun"
textlist=list(text.replace(" ",""))
print(textlist)
for index,char in enumerate(textlist):
    print(char,textlist.count(char))

# 7. Check whether a string contains only digits, only letters, or both.
text="  Python is fun   "
text=text.replace(" ","")
if text.isdigit():
    print("Only digits")
if text.isalpha():
    print("Only letter")
else:
    print("both")
# 8. Replace every occurrence of a substring, then replace only the first occurrence.
text="  Python is fun   "
print(text.replace("n","a"))
print(text.replace("n","a",1))