import os

path = r"C:\Users\ytman\OneDrive\Desktop\SMC\api.env"

# Check if file exists
print("File exists:", os.path.exists(path))

# Read it manually
with open(path, 'r') as f:
    print(f.read())