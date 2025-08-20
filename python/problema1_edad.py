# Problema 1: Verificador de edad legal 
# Entra: edad del usuario (entero >= 0)
# Sale: mensaje indicando si es mayor de edad (>= 18)

def leer_int(prompt):
    while True:
        try:
            value = input(prompt).strip()
            if value == "":
                raise ValueError("Entrada vacía")
            n = int(value)
            if n < 0:
                print("La edad no puede ser negativa. Intenta de nuevo.")
                continue
            return n
        except ValueError:
            print("Debes ingresar un número entero válido. Intenta de nuevo.")

def es_adulto(age: int) -> bool:
    return age >= 18

def main():
    age = leer_int("Ingresa tu edad: ")
    if es_adulto(age):
        print("Eres mayor de edad (18+).")
    else:
        print("Eres menor de edad (<18).")

if __name__ == "__main__":
    main()
