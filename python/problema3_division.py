# Problema 3: Calculadora de división 
# Entra: dos números (float). Controla división por cero.
# Sale: resultado o mensaje de error

def leer_float(prompt):
    while True:
        try:
            value = input(prompt).strip()
            if value == "":
                raise ValueError("Entrada vacía")
            return float(value.replace(",", "."))
        except ValueError:
            print("Debes ingresar un número válido (usa punto o coma). Intenta de nuevo.")

def division_segura(a: float, b: float):
    try:
        return a / b
    except ZeroDivisionError:
        return None

def main():
    a = leer_float("Ingresa el numerador: ")
    b = leer_float("Ingresa el denominador: ")
    resultado = division_segura(a, b)
    if resultado is None:
        print("Error: no se puede dividir por cero.")
    else:
        print(f"Resultado: {a} / {b} = {resultado}")

if __name__ == "__main__":
    main()
