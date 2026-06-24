import re
import hashlib

# Take password input from user
password = input("Enter your password: ")

score = 0

print("\nChecking password requirements...\n")

# Check minimum length
if len(password) >= 8:
    score += 1
else:
    print("Password must be at least 8 characters")

# Check uppercase letter
if re.search("[A-Z]", password):
    score += 1
else:
    print("Uppercase letter is missing")

# Check lowercase letter
if re.search("[a-z]", password):
    score += 1
else:
    print("Lowercase letter is missing")

# Check number
if re.search("[0-9]", password):
    score += 1
else:
    print("Number is missing")

# Check special character
if re.search("[@#$%^&*!]", password):
    score += 1
else:
    print("Special character is missing")

# Final password strength result
print("\nFinal Result:")

if score <= 2:
    print("Password Strength: Weak")

elif score <= 4:
    print("Password Strength: Medium")

else:
    print("Password Strength: Strong")

# Generate Hashes
md5_hash = hashlib.md5(password.encode()).hexdigest()
sha256_hash = hashlib.sha256(password.encode()).hexdigest()

print("\nGenerated Hash Values:")

print("MD5 Hash: ", md5_hash)
print("SHA-256 Hash: ", sha256_hash)

# Security Recommendation
print("\nSecurity Recommendation:")

if score < 5:
    print("Try using uppercase, lowercase, numbers, and special characters for a stronger password.")
else:
    print("Excellent! Your password follows strong security practices.")