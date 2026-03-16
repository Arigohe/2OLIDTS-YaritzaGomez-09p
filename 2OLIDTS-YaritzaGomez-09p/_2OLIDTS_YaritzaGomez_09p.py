MaxTamC = 10
A = [0] * MaxTamC
frente = 0
final = 0
contador = 0

respuesta = input("¿Desea agregar más elementos? (s/n): ").lower()
while respuesta == 's' and contador < MaxTamC:
    if (final + 1) % MaxTamC == frente:
        print("Desbordamiento de cola")
        exit(1)

    elemento = int(input("Ingrese un elemento para la cola: "))
    final = (final + 1) % MaxTamC
    A[final] = elemento

    contador += 1
    print(f"Elemento {contador} agregado a la cola: {elemento}")

    if contador < MaxTamC:
        respuesta = input("¿Desea agregar más elementos? (s/n): ").lower()

# Verificar si la cola está vacía
if frente == final:
    print("La cola está vacía")
    exit(1)

# Mostrar el primer elemento
primerElemento = A[(frente + 1) % MaxTamC]
print(f"El primer elemento de la cola es: {primerElemento}")

# Avanzar frente
frente = (frente + 1) % MaxTamC

# Mostrar todos los elementos en orden de ingreso
print("Elementos de la cola en el orden de ingreso:")
i = (frente + 1) % MaxTamC
while i != (final + 1) % MaxTamC:
    print(A[i], end=" ")
    i = (i + 1) % MaxTamC
print()