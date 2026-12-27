"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""


EXPECTED_BAKE_TIME = 40


def bake_time_remaining(elapsed_bake_time):
    """Calculate the bake time remaining.

    :param elapsed_bake_time: int - baking time already elapsed.
    :return: int - remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """
    return EXPECTED_BAKE_TIME - elapsed_bake_time
    pass



def preparation_time_in_minutes(number_of_layers):
    """ calculate the preparation time in minutes.

    :param number_of_layers: int - the number of layers added to the lasagna.
    :return: int - preparation time in minutes.

    function that takes the number_of_layers you want to add 
    to the lasagna as an argument and returns how many minutes 
    you would spend making them. Assume each layer takes 2 
    minutes to prepare.
    """
    return 2 * number_of_layers



def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """ calculate the elapsed time in minutes.

    :param number_of_layers: int - the number of layers added to the lasagna.
    :param elapsed_bake_time: int - the number of minutes the lasagna has spent baking in the oven already.
    :return: int - the total minutes you have been in the kitchen cooking.

    function should return the total minutes you have been in the kitchen
    cooking — your preparation time layering + the time the lasagna has spent baking in the oven.
    """
    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time
    

