"""
This function uses stack data structure to check
wether provided string contains symmetric braces or not.
"""

def is_symmetric(text: str):

    # Create dictionary to define allowed braces order
    pairs = {
        ")": "(", # reverse order because of LIFO principle
        "]": "[",
        "}": "{"
    }

    # Creaty empty stack object
    stack = []

    # Iterate over the text
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        
        elif ch in ")]}":
            if not stack or stack.pop() != pairs[ch]:
                return print("Not symmetric")
            
    # Check if all stack was used up
    if len(stack) == 0:
        return print("Is symmetric")
    else:
        return print("Not symmetric")


# Tests
is_symmetric("( ){[ 1 ]( 1 + 3 )( ){ }}") #: Симетрично
is_symmetric("( 23 ( 2 - 3);") #: Несиметрично
is_symmetric("( 11 }") #: Несиметрично
