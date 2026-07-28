text = input("Enter a string: ")


text = text.replace(" ", "").lower()

if text == text[::-1]:
    print("Palindrome")
else:
    print("Not a Palindrome")