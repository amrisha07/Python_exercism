""" Rules for Pig Latin"""

def translate(text):
    """Main method to test Pig Latin"""
    
    vowels = ["a", "e", "i", "o", "u"]
    word_list = text.split()

    for index, word in enumerate(word_list):
        if word and word[0].lower() in vowels or word.startswith("xr") or word.startswith("yt"):
            word_list[index] = rule1(word)
        elif "qu" in word and not any(letter in vowels for letter in word[:word.index("qu")]):
            word_list[index] = rule3(word)
        elif word[0] != "y" and "y" in word and not any(letter in vowels for letter in word[:word.index("y")]):
            word_list[index] = rule4(word)
        else:
            word_list[index] = rule2(word,vowels)

    return " ".join(word_list)

def rule1(word):
    """ Rule 1 If the word starts with vowels, 'xr' or 'yt' """
    
    return word + "ay"

def rule2(word, vowels):
    """ Rule 2 If word starts with one or more consonants"""
            
    first_vowel_index = 0
    for index, letter in enumerate(word):
        if letter in vowels:
            first_vowel_index = index
            break
    return word[first_vowel_index:] + word[:first_vowel_index] + "ay"

def rule3(word):
    """ Rule 3 If a word starts with zero or more consonants followed by 'qu' """
    
    qu_index = word.index("qu")
    return word[qu_index+2:] + word[:qu_index+2] + "ay"
        
def rule4(word):
    """ Rule 4 If a word starts with one or more consonants followed by 'y' """
    
    y_index = word.index("y")
    return word[y_index:] + word[:y_index] + "ay"