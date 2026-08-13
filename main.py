def is_palindrome(text):
    # Return True if text is a palindrome (case-insensitive, ignoring spaces)
    pass
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]

text = input()
# Print 'yes' or 'no' based on is_palindrome(text)


print("yes" if is_palindrome(text) else "no")