Python strings: easy start ladder
Dec 14, 2026 · @Naval Singh
Step 0: Warm-up (one line each)
Use text = "Hello World" for all of these.
1. Print the string.
2. Print its length.
3. Print it in UPPERCASE, then in lowercase.
4. Print the first character and the last character.
5. Print the first 5 characters (slicing).
6. Check whether "World" is inside the string (print True or False).
Step 1: Simple methods
Use text = "  python is fun  ".
7. Remove the spaces at both ends with strip().
8. Split it into a list of words.
9. Join the words back with "-" between them.
10. Replace "fun" with "easy".
11. Count how many times the letter "n" appears (use count()).
12. Check whether the string starts with "py" after stripping (startswith()).
Step 2: One loop, one idea
Use text = "banana".
13. Print each character on its own line using a for loop.
14. Print each character with its position (index 0, 1, 2...) using enumerate().
15. Count how many times "a" appears using a loop (no count()).
16. Count how many characters are not "a".
17. Print only the characters at even positions.
18. Build a new string made of every character followed by a "-" ("b-a-n-a-n-a-").
Step 3: Easy decisions
19. Take text = "madam" and print whether it reads the same forwards and backwards (slicing is fine here).
20. Check whether "12345" contains only digits (isdigit()).
21. Check whether "hello" contains only letters (isalpha()).
22. Count the vowels in "education". Only real letters here, no spaces or symbols.
23. Print whether a word is longer than 5 characters.
24. Take two words and print which one is longer.
Hints if you get stuck
• Q5: text[0:5]
• Q8 and Q9: split() gives a list, and "-".join(list) gives a string.
• Q14: for i, ch in enumerate(text):
• Q17: text[::2] is fine, or use i % 2 == 0 in a loop.
• Q22: check ch in "aeiou".
How to work
1.  Try each question for up to 5 minutes. If you are stuck longer, read the hint, then write the code yourself.
2.  Run the code and check that the output looks right.
3.  Send your code for a whole step to Claude in chat. The first review checks correctness only; edge cases come later.
4.  When Steps 0 to 3 feel easy, go back to the earlier Level 1 questions (reverse, palindrome, character frequency) in the string practice doc.