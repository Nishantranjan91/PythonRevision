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

import hashlib

def generate_hash(message):

    # Convert message into bytes
    data = message.encode()

    # Generate SHA-256 hash
    hash_object = hashlib.sha256(data)

    # Convert hash into hexadecimal format
    hash_value = hash_object.hexdigest()

    return hash_value


# Calling the function
message = "Hello Python"

result = generate_hash(message)

print("Original Message:", message)
print("Hash Value:", result)
