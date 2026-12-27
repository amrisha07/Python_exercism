def is_paired(input_string):
    brackets = []
    for char in input_string:
        if char == "(" or char == "{" or char == "[":
            brackets.append(char)
        elif char == ")" or char == "}" or char == "]":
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