
from database import register_user, authenticate_user

# Test user details
name = "Test User"
email = "testuser@example.com"
password = "Test@12345"

# 1. Test registration
print("\nTesting user registration...")

user_id = register_user(name, email, password)

if user_id:
    print(f"Registration successful! User ID: {user_id}")
else:
    print("Registration failed. Email may already exist.")

# 2. Test login with correct password
print("\nTesting login with correct password...")

user = authenticate_user(email, password)

if user:
    print("Login successful!")
    print(user)
else:
    print("Login failed!")

# 3. Test login with incorrect password
print("\nTesting login with incorrect password...")

invalid_user = authenticate_user(email, "WrongPassword123")

if invalid_user is None:
    print("Correctly rejected incorrect password!")
else:
    print("Unexpected result: incorrect password accepted!")
