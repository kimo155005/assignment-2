import random
import string

def generate_password(length):
    all_characters = string.ascii_uppercase + string.ascii_lowercase + string.digits + string.punctuation
    
    password = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
        random.choice(string.punctuation)
    ]
    
    password += random.choices(all_characters, k=length - 4)
    
    random.shuffle(password)
    
    return ''.join(password)

length = int(input("Enter password length: "))
if length < 4:
    print("Password length must be at least 4.")
else:
    print("Generated password:", generate_password(length))

input("Press Enter to exit...")