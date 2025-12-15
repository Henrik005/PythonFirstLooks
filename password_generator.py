import random
import time

def generate_password(length, use_uppercase=True, use_numbers=True, use_special_chars=True):
    lowercase_chars = "abcdefghijklmnopqrstuvwxyz"
    uppercase_chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    number_chars = "0123456789"
    special_chars = "!@#$%^&*()-_=+[]{}|;:,.<>?/"
    all_chars = lowercase_chars
    if use_uppercase:
        all_chars += uppercase_chars
    if use_numbers:
        all_chars += number_chars
    if use_special_chars:
        all_chars += special_chars
    password = ''.join(random.choice(all_chars) for _ in range(length))
    return password
print("Password Generator Module Loaded.")
print("First what is the length of the password you want to generate?")
input_length = int(input())
print("Do you want to include uppercase letters? Y/N")
if input().lower() == 'y':
    include_uppercase = True
else:
    include_uppercase = False
print("Do you want to include numbers? Y/N")
if input().lower() == 'y':
    include_numbers = True
else:
    include_numbers = False
print("Do you want to include special characters? Y/N")
if input().lower() == 'y':
    include_special_chars = True
else:
    include_special_chars = False
generated_password = generate_password(input_length, include_uppercase, include_numbers, include_special_chars)
print("Your generated password is: " + generated_password)
time.sleep(2)
print("Would you like to save this password to a file? Y/N")
if input().lower() == 'y':
    file_path = "generated_password.txt"
    with open(file_path, 'w') as file:
        file.write(generated_password)
    print(f"Password saved to {file_path}")