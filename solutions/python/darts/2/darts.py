import math

""" Calculate Dart score"""
def score(x, y):
    hypotenuse = math.hypot(x,y)
    if hypotenuse <= 1:
        return 10
    if hypotenuse <= 5 :
        return 5
    if hypotenuse <= 10:
        return 1
    return 0