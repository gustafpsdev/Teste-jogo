import random

# o computador escolhe um número secreto de 1 a 100
numero_secreto = random.randint(1, 100)
tentativas = 0

print("Adivinhe o número secreto entre 1 e 100!")

while True:
    palpite = int(input("Seu palpite: "))
    tentativas += 1

    if palpite < numero_secreto:
        print("Muito baixo! Tenta um número maior.")
    elif palpite > numero_secreto:
        print("Muito alto! Tenta um número menor.")
    else:
        print(f"Acertou! Você usou {tentativas} tentativas.")
        break