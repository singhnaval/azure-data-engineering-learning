# Step 1: Simple methods
# Use text = "  python is fun  ".
text = "  python is fun  "
# 7. Remove the spaces at both ends with strip().
print(text.strip())
# 8. Split it into a list of words.
print(text.split())
# 9. Join the words back with "-" between them.
print("-".join(text.split()))
# 10. Replace "fun" with "easy".
print(text.replace("fun","easy"))
# 11. Count how many times the letter "n" appears (use count()).
print(text.count("n"))
# 12. Check whether the string starts with "py" after stripping (startswith()).
print(text.strip().startswith("py"))