
def get_digits(number, count):
    if number<10:
        return count + 1
    else:
        return get_digits(number//10, count+1)    

def get_sum(number): 
    digits = get_digits(number, 0)
    sum = 0
    while number>=10:
        sum = sum + (number%10) ** digits
        number = number//10
    return sum + (number**digits)
    
def is_armstrong_number(number):
    if get_sum(number) == number:
        return True
    else:
        return False
