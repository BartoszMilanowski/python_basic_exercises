import random

uppercase_letters = ['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','Y','Z']

lowercase_letters = []

for letter in uppercase_letters:
    lowercase_letters.append(letter.lower())

numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
special_characters = ['!', '@', '#', '$', '%', '^', '&', '*']

password = []

def get_password_length():
    while True:
        password_length = int(input("Enter password length: "))
        if password_length >= 8:
            return password_length
        print("Password should have at least 8 characters! Try again.")

print("Password generator")
password_length = get_password_length()

while password_length > 0:
    password.append(random.choice(uppercase_letters + lowercase_letters + numbers + special_characters))
    password_length -= 1

password_string = ''.join(password)
print("Generated password: " + password_string)