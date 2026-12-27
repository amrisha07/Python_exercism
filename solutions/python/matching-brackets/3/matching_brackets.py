""" Progarm to check the Matching Brackets"""

def is_paired(input_string):
    """ Function to see if the input string is a string of balanced brackets or not"""
    brackets = []
    for char in input_string:
        if char in {"(", "{", "["}:
            brackets.append(char)
        elif char in {")", "}", "]"}:
            if not brackets:
                return False
            if char == ")" and brackets[-1] != "(":
                return False
            if char == "}" and brackets[-1] != "{":
                return False
            if char == "]" and brackets[-1] != "[":
                return False
            brackets.pop()
    return not brackets