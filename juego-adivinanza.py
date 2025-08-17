



import random


numero_secreto = random.randint(1,100)
cant_intentos = 0
cant_max_intentos = 8
adivinado = False 

print("Bienvenido a adivinar el numero secreto")

while not adivinado and cant_intentos < cant_max_intentos:
    numero = int(input("Introduce un numero del 1 al 100: "))
    if numero == numero_secreto:
        print("GANASTE")
        adivinado = True
    elif numero < numero_secreto:
        print("El numero es mayor al ingresado")
    else:
        print("El numero es menor al ingresado")