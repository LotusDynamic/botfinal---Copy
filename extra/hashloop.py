import hashlib


while True:
    num = input("INP = ")
    hash_value = hashlib.sha256(str(num).encode()).hexdigest()
    print(hash_value)