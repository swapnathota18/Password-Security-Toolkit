
import math
import string


def calculate_entropy(password: str) -> float:

    charset = 0

    if any(char.islower() for char in password):
        charset += 26

    if any(char.isupper() for char in password):
        charset += 26

    if any(char.isdigit() for char in password):
        charset += 10

    if any(char in string.punctuation for char in password):
        charset += len(string.punctuation)

    if not password or charset == 0:
        return 0.0

    entropy = len(password) * math.log2(charset)

    return round(entropy, 2)
