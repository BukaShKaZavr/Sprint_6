import random


def random_number():
    return f'+7{random.randint(1000000000, 9999999999)}'

def random_date():
    return f'{random.randint(1, 31)}.{random.randint(1, 12)}.2027'