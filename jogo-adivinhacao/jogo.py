import random

# O computador escolhe um número secreto entre 1 e 20.
secret_number = random.randint(1, 20)
attempts = 0
max_attempts = 5

print("=== Jogo de Adivinhação ===")
print("Tente descobrir o número secreto entre 1 e 20.")
print(f"Você tem {max_attempts} tentativas.")

while attempts < max_attempts:
    try:
        guess = int(input("Digite seu palpite: "))
    except ValueError:
        print("Digite um número inteiro, por favor.")
        continue

    attempts += 1

    if guess == secret_number:
        print(f"Parabéns! Você acertou em {attempts} tentativa(s)!")
        break
    elif guess < secret_number:
        print("O número secreto é MAIOR.")
    else:
        print("O número secreto é MENOR.")

    print(f"Tentativas restantes: {max_attempts - attempts}")

if attempts == max_attempts and guess != secret_number:
    print(f"Fim de jogo! O número secreto era {secret_number}.")
