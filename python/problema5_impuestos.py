
# Problema 5: Comprobador de obligación fiscal según rango del IVA en Colombia 2025

def leer_ingreso(prompt):
    while True:
        try:
            val = input(prompt).strip()
            if val == "":
                raise ValueError("Entrada vacía")
            ingreso = float(val.replace(",", "."))
            if ingreso < 0:
                print("El ingreso no puede ser negativo. Intenta de nuevo.")
                continue
            return ingreso
        except ValueError:
            print("Debes ingresar un número válido. Intenta de nuevo.")

def debe_pagar_por_iva(ingreso):
    # Simula criterios de IVA: ingresos que representan tarifa general (19%)
    # - ingreso < 1000: exento (0%)
    # - 1000 <= ingreso < 5000: reducido (5%)
    # - ingreso >= 5000: tarifa general (19%)
    if ingreso < 1000:
        return False, "0%"  # exento
    elif ingreso < 5000:
        return False, "5%"  # tarifa reducida
    else:
        return True, "19%"  # tarifa general

if __name__ == "__main__":
    edad = None
    # seguimos el criterio de mayoría de edad como condición adicional
    while True:
        try:
            edad_val = input("Edad (años): ").strip()
            edad = int(edad_val)
            if edad < 0:
                print("Edad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Ingresa una edad válida (entero).")

    ingreso = leer_ingreso("Ingresos mensuales (en COP, valor simulado): ")

    obligado, categoria = debe_pagar_por_iva(ingreso)

    print(f"Ingreso clasificado como tarifa de IVA: {categoria}")
    if edad >= 18 and obligado:
        print("Según el criterio IVA 2025, debes pagar impuestos (tarifa general)")
    else:
        print("No estás obligado a pagar impuestos según tarifa de IVA aplicable.")
