import random
a = "abcdefghijklmnopqrstuvwxyz"
b = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
c = "1234567890"
d = "!@#$%^&*()"
full_password = a + b + c + d 
for i in range(8):
    print(random.choice(full_password), end = "")
    