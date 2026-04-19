import secrets
import string

def password_settings():
    print("Welcome to the Password Generator!")
    pass_length = int(input("Password length (default 12): ") or 12)
    use_upper = input("Uppercase? (y/n): ").lower() == "y"
    use_lower = input("Lowercase? (y/n): ").lower() == "y"
    use_digits = input("Digits? (y/n): ").lower() == "y"
    use_symbols = input("Symbols? (y/n): ").lower() == "y"
    avoid_ambiguous = input("Exclude ambiguous characters? (y/n): ").lower() == "y"

    return pass_length, use_upper, use_lower, use_digits, use_symbols, avoid_ambiguous

def generate_password(pass_length, use_upper, use_lower, use_digits, use_symbols, avoid_ambiguous):
    
    charset = ""
    mandatory_chars = []

    if use_upper:
        charset += string.ascii_uppercase
        mandatory_chars.append(secrets.choice(string.ascii_uppercase))
    if use_lower:
        charset += string.ascii_lowercase
        mandatory_chars.append(secrets.choice(string.ascii_lowercase))
    if use_digits:
        charset += string.digits
        mandatory_chars.append(secrets.choice(string.digits))
    if use_symbols:
        charset += string.punctuation
        mandatory_chars.append(secrets.choice(string.punctuation))
    if avoid_ambiguous:
        ambiguous = "O0Il1"
        charset = ''.join(c for c in charset if c not in ambiguous)
        mandatory_chars = [c for c in mandatory_chars if c not in ambiguous]

    if not charset:
        raise ValueError("No characters selected for password!")
    

    remaining_length = pass_length - len(mandatory_chars)
    password_chars = mandatory_chars + [secrets.choice(charset) for _ in range(remaining_length)]

    secrets.SystemRandom().shuffle(password_chars)

    return ''.join(password_chars)

def main():
    pass_length, use_upper, use_lower, use_digits, use_symbols, avoid_ambiguous = password_settings()
    password = generate_password(pass_length, use_upper, use_lower, use_digits, use_symbols, avoid_ambiguous)
    print(f"Ecco la tua password: {password}")

if __name__ == "__main__":
    main()