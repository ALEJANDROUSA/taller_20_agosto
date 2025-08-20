#!/usr/bin/env python3
# Problema 4: Verificador par o impar 
# Entra: entero
# Sale: indica si es par o impar

def leer_int(prompt):
    while True:
        try:
            value = input(prompt).strip()
            if value == "":
                raise ValueError("Entrada vacía")
            return int(value)
        except ValueError:
            print("Debes ingresar un número entero válido. Intenta de nuevo.")

def es_par(n: int) -> bool:
    return n % 2 == 0

def main():
    n = leer_int("Ingresa un número entero: ")
    print("Es par." if es_par(n) else "Es impar.")

if __name__ == "__main__":
    main()
