import os

def clear_terminal():
    """Clear the terminal screen"""
    # For Windows
    if os.name == 'nt':
        os.system('cls')
    # For Mac/Linux
    else:
        os.system('clear')


