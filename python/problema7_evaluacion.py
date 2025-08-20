# Problema 7: Evaluación de empleados 
# Supuestos (ajustables):
#   puntuación ∈ {0.0, 0.4, ≥0.6}  -> niveles: Inaceptable, Aceptable, Meritorio
#   recompensa = puntuación * BASE (BASE=2400000 COP como ejemplo)
# Valores fuera del dominio se rechazan con mensaje.

BASE = 2400000  # COP

def puntuacion(prompt="Puntuación (0.0, 0.4 o >= 0.6): "):
    while True:
        try:
            raw = input(prompt).strip().replace(",", ".")
            if raw == "":
                raise ValueError("vacío")
            puntaje = float(raw)
            if puntaje == 0.0 or puntaje == 0.4 or puntaje >= 0.6:
                return puntaje
            print("Puntuación inválida. Debe ser 0.0, 0.4 o >= 0.6.")
        except ValueError:
            print("Ingresa un número válido.")

def nivel_y_bonus(puntaje: float):
    if puntaje == 0.0:
        return ("Inaceptable", 0)
    if puntaje == 0.4:
        return ("Aceptable", int(puntaje * BASE))
    # puntaje >= 0.6
    return ("Meritorio", int(puntaje * BASE))

def main():
    puntaje = puntuacion()
    nivel, bono = nivel_y_bonus(puntaje)
    print(f"Nivel: {nivel}")
    print(f"Recompensa (COP): {bono:,}".replace(",", "."))

if __name__ == "__main__":
    main()
