Python string practice questions
Dec 13, 2026 · @Naval Singh
Level 1: Basics
Target: under 3 minutes per question. Tick a question only when you solved it without looking anything up.
1. Reverse a string without using [::-1] or reversed().
2. Count the vowels and consonants in a string.
3. Check whether a string is a palindrome, ignoring case and spaces.
4. Convert a string to title case without .title().
5. Remove all whitespace from a string, then remove only the leading and trailing whitespace.
6. Count how many times each character appears in a string.
7. Check whether a string contains only digits, only letters, or both.
8. Replace every occurrence of a substring, then replace only the first occurrence.


Level 2: Intermediate
Target: under 8 minutes per question.
9. Check whether two strings are anagrams.
10. Find the first non-repeating character in a string.
11. Find the longest word in a sentence.
12. Remove duplicate characters while keeping the original order ("programming" becomes "progamin").
13. Reverse the order of words in a sentence ("I love Python" becomes "Python love I").
14. Reverse each word but keep the word order ("I love Python" becomes "I evol nohtyP").
15. Compress a string ("aaabbc" becomes "a3b2c1").
16. Check whether one string is a rotation of another ("abcd" and "cdab").
17. Find the most frequent character, and break ties by the earliest occurrence.
18. Check whether a string has balanced brackets: (), [], {}.


Level 3: Advanced
Target: under 20 minutes per question. State the time and space complexity aloud for each solution.
19. Find the longest substring without repeating characters (sliding window).
20. Find the longest palindromic substring.
21. Group a list of words into anagram groups (["eat","tea","tan","ate","nat","bat"]).
22. Implement strStr(): return the index of the first occurrence of a needle in a haystack without using find() or index().
23. Given two strings, find the minimum window in the first that contains all characters of the second.
24. Check whether a string can be rearranged into a palindrome.
25. Implement a basic string-to-integer function that handles spaces, signs and invalid input.
26. Return the longest common prefix of a list of strings.


Level 4: Python-specific concepts
Answer these aloud in about 30 seconds each, as in an interview.
27. Why are strings immutable? What does building a large string with += in a loop cost, and what should you use instead?
28. What is the difference between str.split() and str.split(" ") when the text has multiple spaces?
29. Compare % formatting, .format() and f-strings. When would you choose each?
30. What is the difference between str and bytes? How do you handle encoding errors when reading a file?
31. What does is vs == do with strings? What is string interning?
32. How does re.match differ from re.search and re.findall? What is a greedy vs non-greedy pattern?


Level 5: Data-engineering flavour
These mirror real pipeline work, so interviewers for a data engineer role like them.
33. Clean a messy column: trim spaces, lowercase, remove special characters, and standardise phone numbers to one format.
34. Parse a log line such as 2026-12-01 10:15:32 ERROR [orders] Timeout after 30s into a dictionary with timestamp, level, service and message. Do it once with split() and once with a regex.
35. Extract all email addresses and domains from a block of text using regex.
36. Given a list of ADLS file paths (/raw/sales/2026/12/13/file.csv), extract the dataset name and the date from each.
37. Mask PII: show only the last 4 digits of a card number and hide the middle of an email (j****@gmail.com).
38. Detect fuzzy duplicates in customer names ("Jon Smith" vs "John Smith"). Which approach would you use, and what are its limits at scale?


How to use these questions
• Time yourself: Level 1 under 3 minutes each, Level 2 under 8, Level 3 under 20.
• For each solution, say its time and space complexity aloud.
• For every question, list the edge cases: empty string, one character, Unicode, mixed case.
• Send your answers to Claude in chat, for example "Level 2, questions 9 to 14", to get a code review, edge cases and cleaner versions.