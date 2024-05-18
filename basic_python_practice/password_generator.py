import random
import string

def get_valid_password_length():
    while True:
        try:
            password_length = int(input("How many characters would you like your password to be? "))
            if password_length <= 0:
                print("Error: Please input a positive integer greater than 0.")
            else:
                return password_length
        except ValueError:
            print("Error: Please input a valid integer.")

def generate_random_character(include_symbols=True):
    valid_chars = string.ascii_letters + string.digits
    if include_symbols:
        valid_chars += string.punctuation
    return random.choice(valid_chars)

# Example usage:
def generate_password(password_length: int, include_symbols=True):
    password = ""
    for _ in range(password_length):
        password += generate_random_character(include_symbols)
    return password

print("Welcome to my password generator! I will generate a password of a specified length for you!")
password_length = get_valid_password_length()
special_characters = input("Would you like special characters? (Answer Yes or Y for yes, and No or N for no) ")

yes = ["yes", "y"]
no = ["no", "n"]

if special_characters.lower() in no:
    include_symbols = False
else:
    include_symbols = True

password = generate_password(password_length, include_symbols)

print(f"Your password is: {password}")