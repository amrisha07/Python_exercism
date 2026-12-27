""" Code to find Rotational Cipher """
import string


def rotate(text, key):
    """ Method which takes the text and key and on the basis of the key give sthe result of rotational cipher"""
    rotational_cipher_result = ""
    
    if key == 0 or key == 26:
        return text

    for char in text:
        if char in string.ascii_lowercase:
            alphabet = string.ascii_lowercase
            char_index =  alphabet.index(char.lower())
            rotational_cipher_result += alphabet[new_letter(char_index, key)]
        if char in string.ascii_uppercase:
            alphabet = string.ascii_uppercase
            char_index =  alphabet.index(char.upper())
            rotational_cipher_result += alphabet[new_letter(char_index, key)]
        if char not in string.ascii_letters:
            rotational_cipher_result += char
    return rotational_cipher_result

def new_letter(index, key):

    new_index = index+key
    return new_index % 26