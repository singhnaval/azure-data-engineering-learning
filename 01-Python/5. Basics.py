from loguru import logger
from collections import Counter

# 1. Reverse a string without using [::-1] or reversed().

text="python"
result=""
for char in text:
    result=char+result
logger.info(result)

# 2. Count the vowels and consonants in a string.
words="      Python is fun       "
vowels=consonants=0
for char in words.lower():
    if char.isalpha():
        if char in ("aeiou"):
            vowels+=1
        else:
            consonants+=1
logger.info(f"Vowel count: {vowels} Consonant count: {consonants}")
            
# 3. Check whether a string is a palindrome, ignoring case and spaces.
cleaned=words.replace(" ","").lower()
logger.info(f"Palindrome" if words==words[::-1] else "Not palindrome")
# 4. Convert a string to title case without .title().
title=" ".join(word.capitalize() for word in words.split())
logger.info(title)

# 5. Remove all whitespace from a string, then remove only the leading and trailing whitespace.
logger.info(words.replace(" ","")) # remove all whitespace
logger.info(words.strip())# remove leading and trailing wh

# 6. Count how many times each character appears in a string.
words="aaa bbb ccc ddd"
counts=Counter(words.replace(" ",""))
logger.info(counts)

# 7. Check whether a string contains only digits, only letters, or both.
string="123 this is python"
if string.replace(" ","").isalpha():
    logger.info("Only letters")
elif(string.replace(" ","").isnumeric()):
    logger.info("Only digits")
elif(string.replace(" ","").isalnum()):
    logger.info("Both letters and numbers")
else:
    logger.info("Empty or any other characters")

# 8. Replace every occurrence of a substring, then replace only the first occurrence.
logger.info(string.replace("t","o")) # replace every occurance
logger.info(string.replace("t","o",1)) # replace only the first occurance