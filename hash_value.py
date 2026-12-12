# Using the built-in hash() function
# num = 100

# result = hash(num)

# print(result)




# Creating a hash using SHA-256
# import hashlib

# text = "Hello"

# result = hashlib.sha256(text.encode())

# print(result.hexdigest())





# Generate a Hash Value Using SHA-256

# import hashlib

# def generate_hash(message):

#     # Convert message into bytes
#     data = message.encode()

#     # Generate SHA-256 hash
#     hash_object = hashlib.sha256(data)

#     # Convert hash into hexadecimal format
#     hash_value = hash_object.hexdigest()

#     return hash_value


# # Calling the function
# message = "Hello Python"

# result = generate_hash(message)

# print("Original Message:", message)
# print("Hash Value:", result)





# Password Hashing and Verification System

# import hashlib
# import secrets    
# import hmac


# def generate_password_hash(password):

#     # Generate a random salt
#     salt = secrets.token_bytes(16)

#     # Generate password hash
#     password_hash = hashlib.pbkdf2_hmac(
#         'sha256',
#         password.encode(),
#         salt,
#         200000
#     )

#     return salt, password_hash


# def verify_password(password, salt, stored_hash):

#     # Generate hash of entered password
#     new_hash = hashlib.pbkdf2_hmac(
#         'sha256',
#         password.encode(),
#         salt,
#         200000
#     )

#     # Compare both hash values securely
#     return hmac.compare_digest(new_hash, stored_hash)


# # User registration
# username = "Rahul"
# password = "Python@123"

# salt, stored_hash = generate_password_hash(password)

# print("Registration Successful!")
# print("Username:", username)
# print("Stored Salt:", salt.hex())
# print("Stored Hash:", stored_hash.hex())


# # User login
# entered_password = input("\nEnter Your Password: ")

# if verify_password(entered_password, salt, stored_hash):
#     print("Login Successful!")
# else:
#     print("Incorrect Password!")
