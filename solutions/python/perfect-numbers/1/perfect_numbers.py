""" Program to find the perfect numbers"""
import math

def classify(number):
    """ A perfect number equals the sum of its positive divisors.

    :param number: int a positive integer
    :return: str the classification of the input integer
    """
    if number <= 0:
        raise ValueError("Classification is only possible for positive integers.")
    if number == 1:
        return "deficient"
    square_root = math.ceil(math.sqrt(number))
    factors = set()
    index = 2
    while index <= square_root:
        if number%index == 0:
            quotient = number//index
            if number != index and number != quotient:
                factors.add(index)
                factors.add(quotient)
            else:
                break;
        index = index + 1

    factors_sum = sum(factors, 1)

    if factors_sum == number:
        return "perfect"
    if factors_sum < number:
        return "deficient"
    else:
        return "abundant"
