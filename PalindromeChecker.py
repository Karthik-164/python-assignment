# Q17 Palindrome

text = input("Enter word/number: ")
if text.lower() == text[::-1].lower():
    print("PALINDROME")
else:
    print("NOT PALINDROME")