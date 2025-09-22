"""déterine si un nombre est premier"""
from math import sqrt

def isprime (p):
    """ 
    Verifie si un nombre est premier.
    Args :
        p : nombre entier
    Returns :
        booléens qui dit si p est premier ou non
    """
    premier = True
    if p <2 :
        return False
    for d in range (2,int(sqrt (p))+1) :
        if p % d  == 0 :
            premier= False
            return premier
    return premier

print(isprime(8))
