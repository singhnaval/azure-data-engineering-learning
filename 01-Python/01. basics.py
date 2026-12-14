# Level 1: Basics
# Target: under 3 minutes per question. Tick a question only when you solved it without looking anything up.


# 1. Reverse a string without using [::-1] or reversed().
text="this is my first question to solve"
newtext=''
for char in text[::-1]:
    newtext+=char
print(newtext)

# 2. Count the vowels and consonants in a string.
consonants=0
vowels=0
for char in text:

    if char.lower() in ['a','e','i','o','u']:
        vowels+=1
    else:
        consonants+=1
print(f"vowels: {vowels} and consonants: {consonants}")

# 3. Check whether a string is a palindrome, ignoring case and spaces.
text="naval"
if text==text[::-1]:
    print("String is a palindrome")
else:
    print("String is not palindrome")
# 4. Convert a string to title case without .title().
text="this is my first question to solve"
# for i in text:
# 5. Remove all whitespace from a string, then remove only the leading and trailing whitespace.
text="  this is my first question to solve   "
print(text.strip(" ")) # Remove all whitespace
print(text.lstrip(" ")) # remove only leading whitespace
print(text.rstrip(" ")) # remove only trailing whitespace

# 6. Count how many times each character appears in a string.
text="this is my first question to solve"
val=0
for char in text:
    val=text.count(char)
    print(val)
# 7. Check whether a string contains only digits, only letters, or both.
text="Pythonversion12"
if text.isalpha():
    print("A string contains letters only")
elif text.isdigit():
    print("A string contains digits only")
elif text.isalnum():
    print("A string contains digit and letters both")
# 8. Replace every occurrence of a substring, then replace only the first occurrence.
text="this is my first question to solve"
print(text.replace("i","o"))
print(text.replace("i","o",1))