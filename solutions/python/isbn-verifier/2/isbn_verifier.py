""" code for ISBN Verifier"""

def is_valid(isbn):
    """ Method to find valid ISBN number"""
    valid_char = {"0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "-", "X"}

    if len(isbn) < 10 :
        return False
        
    sum = 0
    number_count = 0
    multiplication_factor = 10
    for number in isbn:
        if number not in valid_char:
            return False
        if number == "-":
            continue
        if number == "X":
            sum = sum + 10
            number_count = number_count + 1
        elif number.isdigit():
            number_count = number_count + 1
            sum = sum + (multiplication_factor * int(number))
            multiplication_factor = multiplication_factor - 1
        else:
            return False
    if sum % 11 == 0 and number_count == 10 :
        return True
    return False