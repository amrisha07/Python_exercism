"""
This exercise stub and the test suite contain several enumerated constants.

Enumerated constants can be done with a NAME assigned to an arbitrary,
but unique value. An integer is traditionally used because it’s memory
efficient.
It is a common practice to export both constants and functions that work with
those constants (ex. the constants in the os, subprocess and re modules).

You can learn more here: https://en.wikipedia.org/wiki/Enumerated_type
"""

# Possible sublist categories.
# Change the values as you see fit.
SUBLIST = 1
SUPERLIST = 2
EQUAL = 3
UNEQUAL = 0


def sublist(list_one, list_two):

    """ Method to find sublist relation"""

    len_one = len(list_one)
    len_two = len(list_two)

    if len_one == len_two and len_one == 0:
        return EQUAL

    if len_one < len_two:
        if len_one == 0:
            return SUBLIST
        return relation(list_one, list_two, False, len_one, len_two)
    if len_one > len_two:
        if len_two == 0:
            return SUPERLIST
        return relation(list_two, list_one, True, len_two, len_one)
    if list_one == list_two:
        return EQUAL
    return UNEQUAL

def relation(list_one, list_two, flag, len_one, len_two):

    """ Method to clasify relations at granular level"""
    index = 0
    index_two = 0
    while len_one > index and len_two > index_two:
        if list_one[index] != list_two[index_two]:
            index = 0
            index_two = index_two + 1
            continue
        index = index + 1
        temp = index_two
        index_two = index_two + 1
        while len_one > index and len_two > index_two:
            if list_one[index] != list_two[index_two]:
                index = 0
                index_two = temp + 1
                break
            index = index + 1
            index_two = index_two + 1
    if index == len_one:
        if flag:
            return SUPERLIST
        return SUBLIST
    return UNEQUAL