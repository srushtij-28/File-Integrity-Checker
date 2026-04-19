import hashlib

def get_hash(filename):
    with open(filename, "rb") as file:
        return hashlib.sha256(file.read()).hexdigest()

file1 = input("Enter file name: ")

try:
    original_hash = get_hash(file1)

    print("\nSHA256 Hash:")
    print(original_hash)

    check = input("\nCheck file again? (yes/no): ").lower()

    if check == "yes":
        new_hash = get_hash(file1)

        if original_hash == new_hash:
            print("File unchanged.")
        else:
            print("File modified.")

except FileNotFoundError:
    print("File not found.")
