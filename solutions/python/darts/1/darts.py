import math

def score(x, y):
    hypotenuse = math.hypot(x,y)
    if hypotenuse <= 1:
        return 10
    elif hypotenuse <= 5 :
        return 5
    elif hypotenuse <= 10:
        return 1
    else:
        return 0