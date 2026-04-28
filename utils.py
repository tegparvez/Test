import random
import string


def generate_random_string(length=8):
    return ''.join(random.choice(string.ascii_letters) for _ in range(length))
