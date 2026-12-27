"""Method to get the number divisibility"""

def convert(number):

    """ Code Logic """
    result = ""

    if number%3 !=0 and number%5 !=0 and number%7 !=0: 
        return str(number)   
        
    if number%3 == 0:
        result = result+"Pling"
    if number%5 == 0:
        result = result+"Plang"
    if number%7 == 0:
        result = result+"Plong"
    return result
 
