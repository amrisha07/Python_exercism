""" program to find Isogram """
def is_isogram(phrase):
    """ Code to find Isogram using set and ignore space and hypen"""
    if len(phrase) == 0:
        return True
        
    phrase = phrase.lower()
    letters = set()
    for char in phrase:
        if char == "-" or char == " ":
            continue
        if char in letters:
            return False
        letters.add(char)
    return True