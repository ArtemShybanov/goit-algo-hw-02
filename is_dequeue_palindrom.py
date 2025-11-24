'''
This function is checking out if provided text is palindrome.
The function normilize the string before further processing.
'''

from collections import deque

def is_palindrome(text: str):

    # Remove spaces and make lower all upper case characters
    normalized = "".join(i.lower() for i in text if not i.isspace())

    # Create deque object from normalized string
    dq = deque(normalized)

    # Check if not polindrome
    while len(dq) > 1: # handle edge case, when deque has odd number of chars
        left = dq.popleft()
        right = dq.pop()
        if left != right:
            return False
    # Else palindrome
    return True

print(is_palindrome("In God we trust"))
print(is_palindrome("Race car"))
print(is_palindrome("Hello World"))
print(is_palindrome("Taco cat"))