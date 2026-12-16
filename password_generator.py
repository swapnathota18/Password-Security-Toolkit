
import secrets
import string


def generate_password(
    length=16,
    use_lowercase=True,
    use_uppercase=True,
    use_digits=True,
    use_symbols=True
):
    if length < 8:
        raise ValueError("Password length must be at least 8.")

    character_sets = []

    if use_lowercase:
        character_sets.append(string.ascii_lowercase)

    if use_uppercase:
        character_sets.append(string.ascii_uppercase)

    if use_digits:
        character_sets.append(string.digits)

    if use_symbols:
        character_sets.append(string.punctuation)

    if not character_sets:
        raise ValueError("Select at least one character type.")

    if length < len(character_sets):
        raise ValueError("Length is too short for selected options.")

    # Guarantee at least one character from each selected category
    password = [
        secrets.choice(char_set)
        for char_set in character_sets
    ]

    # Combine all selected character types
    all_characters = "".join(character_sets)

    # Fill the remaining password length
    while len(password) < length:
        password.append(secrets.choice(all_characters))

    # Securely shuffle the password
    secrets.SystemRandom().shuffle(password)

    return "".join(password)
