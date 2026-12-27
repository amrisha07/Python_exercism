def response(hey_bob):
    
    if hey_bob.isupper():
        if hey_bob.endswith('?'):
            return "Calm down, I know what I'm doing!"
        return 'Whoa, chill out!'
    elif hey_bob.strip().endswith('?'):
        return 'Sure.'    
    elif not hey_bob.strip():
        return 'Fine. Be that way!'
    else:
        return 'Whatever.'
