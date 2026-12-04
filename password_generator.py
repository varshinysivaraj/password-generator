import string
import secrets
characters=string.ascii_letters + string.digits + string.punctuation
length=int(input("Enter password length:"))
password=''.join(secrets.choice(characters) for i in range(length))
print("Your generated password is:",password)
