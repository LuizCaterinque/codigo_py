import random

caracteres = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890,.<>"

comprimento = int(input("Digite o comprimento da senha: "))

senha = ""

for i in range(comprimento):
    senha = senha + random.choice(caracteres)

print("Sua senha gerada é:", senha)
