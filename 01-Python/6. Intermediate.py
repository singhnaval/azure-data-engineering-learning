from loguru import logger

# Level 2: Intermediate
# Target: under 8 minutes per question.
# 9. Check whether two strings are anagrams.
result=0
string1="race"
string2="care"
list1=(list(string1))
list2=list(string2)
logger.info(all(item in list2 for item in list1))
# 10. Find the first non-repeating character in a string.
for id,char in enumerate(string1):
    if char.index(string1,id+1):
        logger.info(char)

# 11. Find the longest word in a sentence.
# 12. Remove duplicate characters while keeping the original order ("programming" becomes "progamin").
# 13. Reverse the order of words in a sentence ("I love Python" becomes "Python love I").
# 14. Reverse each word but keep the word order ("I love Python" becomes "I evol nohtyP").
# 15. Compress a string ("aaabbc" becomes "a3b2c1").
# 16. Check whether one string is a rotation of another ("abcd" and "cdab").
# 17. Find the most frequent character, and break ties by the earliest occurrence.
# 18. Check whether a string has balanced brackets: (), [], {}.
