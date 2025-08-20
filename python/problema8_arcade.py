# Problema 8: Precios de Arcade 
# Supuestos de categorías (ajustables y documentados):
#   0-3 años: gratis
#   4-12 años: 5000
#   13-64 años: 12000
#   65+ años: 7000

def leer_int(prompt, min_value=None):
    while True:
        try:
            value = input(prompt).strip()
            if value == "":
                raise ValueError("Entrada vacía")
            n = int(value)
            if min_value is not None and n < min_value:
                print(f"Debe ser >= {min_value}.")
                continue
            return n
        except ValueError:
            print("Ingresa un entero válido.")

def precio_ticket(age: int) -> int:
    if age <= 3:
        return 0
    if age <= 12:
        return 5000
    if age <= 64:
        return 12000
    return 7000

def main():
    edad = leer_int("Edad del cliente: ", min_value=0)
    precio = precio_ticket(edad)
    print(f"Precio del ticket (COP): {precio:,}".replace(",", "."))

if __name__ == "__main__":
    main()
