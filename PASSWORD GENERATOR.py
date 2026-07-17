import random
import string

# Password Generator

print("===== PASSWORD GENERATOR =====")

# Get password length from the user
length = int(input("Enter the desired password length: "))

# Characters to use in the password
characters = (
    string.ascii_letters +      # A-Z, a-z
    string.digits +             # 0-9
    string.punctuation          # Special characters
)

# Generate the password
password = ''.join(random.choice(characters) for _ in range(length))

# Display the generated password
print("\nGenerated Password:")
print(password)