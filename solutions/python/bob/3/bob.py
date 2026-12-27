""" This function is to describe Bob vocabulary """
def response(hey_bob):
    """ Function uses if else statement to give a proper response"""
    
    if hey_bob.isupper():
        if hey_bob.endswith('?'):
            return "Calm down, I know what I'm doing!"
        return 'Whoa, chill out!'
    if hey_bob.strip().endswith('?'):
        return 'Sure.'    
    if not hey_bob.strip():
        return 'Fine. Be that way!'
    else:
        return 'Whatever.'
