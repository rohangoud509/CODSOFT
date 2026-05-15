import random
import string

def generate_password(length):
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    all_characters = lowercase + uppercase + digits + symbols
    
    password = ''.join(random.choice(all_characters) for _ in range(length))
    
    return password

def main():
    while True:
        try:
            length = int(input("Enter the desired length of your password: "))
            if length <= 0:
                print("Please enter a positive integer.")
            else:
                break
        except ValueError:
            print("Please enter a valid number.")
    
    password = generate_password(length)
    print("Your generated password is:", password)

if __name__ == "__main__":
    main()