int(input("Ingresa un número para calcular su factorial: "))
factorial = 1

# El factorial de 0 y 1 es 1. Los números negativos no tienen factorial.
if numero < 0:
    print("El factorial no existe para números negativos.")
elif numero == 0:
    print("El factorial de 0 es 1.")
else:
    for i in range(1, numero + 1):
        factorial *= i
    print(f"El factorial de {numero} es {factorial}.")
    }
}