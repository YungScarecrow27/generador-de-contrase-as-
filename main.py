import random

caracteres =  "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

password_lenght= int(input("ingrese la longitud de su contraseña:"))

password = " " 

for i in range(password_lenght):
    password += random.choice(caracteres)

print(password)


