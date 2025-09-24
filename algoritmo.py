import random
numero_secreto = random.randint(1, 10)
print("¡Bienvenido al juego de adivinar el número!")
print("He elegido un número entre 1 y 10, trata de adivinarlo.")

# Bucle hasta que el usuario acierte
intentos = 0
max_intentos = 5
while intentos < max_intentos:
    intento = int(input("Ingresa tu número: "))
    intentos += 1

    if intento == numero_secreto:
        print("Correcto! ")
        break
    elif intento < numero_secreto:
        print("El número secreto es mayor. Intenta de nuevo.")
        print(f"Te quedan {max_intentos - intentos} intento(s).")
    else:
        print("El número secreto es menor. Intenta de nuevo.")
        print(f"Te quedan {max_intentos - intentos} intento(s).")

if intentos == max_intentos:
    print("se acabaron los intentos")