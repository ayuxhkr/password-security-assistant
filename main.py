import random
import string

password = input("Enter ur pass bro: ")

has_uppercase = False
has_lowercase = False
has_number = False
has_symbol = False

for character in password:

    if character.isupper():
        has_uppercase = True

    if character.islower():
        has_lowercase = True

    if character.isdigit():
        has_number = True

    if not character.isalnum():
        has_symbol = True

print("Password analysis report")
print("-" * 30)

print("Length check : ", "PASS" if len(password) >=12 else "fail")
print("Uppercase check : ", "PASS" if has_uppercase else "fail")
print("lowercase check : ", "PASS" if has_lowercase else "fail")
print("Number check : ", "PASS" if has_number else "fail")
print("Symbol check : ", "PASS" if has_symbol else "fail")

is_strong = (
    len(password) >= 12
    and has_uppercase
    and has_lowercase
    and has_number
    and has_symbol
)

if is_strong:
    print("Overall Result : Strong Password")
else:
    print("Overall result : weak pass") 

    uppercase = random.choice(string.ascii_uppercase)
    lowercase = random.choice(string.ascii_lowercase)
    number = random.choice(string.digits)
    symbol = random.choice("!@#$%&")

    remaining = ''.join(
        random.choice(
            string.ascii_letters + string.digits + "!@#$%&"
        )
        for _ in range(12)
    )   

    suggested_password = (
        uppercase + lowercase + number + symbol + remaining
    )

    suggested_password = ''.join(
        random.sample(
            suggested_password, len(suggested_password)
        )
    )

    print("suggested password : ", suggested_password)
