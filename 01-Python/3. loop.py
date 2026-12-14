# Step 2: One loop, one idea
# Use text = "banana".
text = "banana"
# 13. Print each character on its own line using a for loop.
for char in text:
    print(char)

# 14. Print each character with its position (index 0, 1, 2...) using enumerate().
for index,char in enumerate(text):
    print(char,index)
# 15. Count how many times "a" appears using a loop (no count()).
count=0
for char in text:
    if char == 'a':
        count+=1
print(count)
# 16. Count how many characters are not "a".
count=0
for char in text:
    if char != 'a':
        count+=1
print(count)
# 17. Print only the characters at even positions.
for index,char in enumerate(text):
    if index%2 == 0:
        print(char)

# 18. Build a new string made of every character followed by a "-" ("b-a-n-a-n-a-").
result=""
for char in text:
    result+=char+"-"
print(result)