""" Program for Pangram using string ascii_lowercase method"""

import string

def is_pangram(sentence):

    """Simple code to find if a sentence is pangram"""
    alphabet = set(string.ascii_lowercase)
    return alphabet.issubset(sentence.lower())