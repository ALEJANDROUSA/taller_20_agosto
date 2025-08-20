# Problema 6: Asignación grupal 
# Supuestos comunes de aula (ajustables y documentados):
# - Grupo A: mujeres con nombre que comienza por letra < 'M' (alfabético) o
#            hombres con nombre que comienza por letra > 'N'.
# - En otro caso, Grupo B.
# El género se ingresa como 'M'/'F' o palabras (masculino/femenino).

def definir_genero(g: str) -> str:
    g = g.strip().lower()
    if g in {"f", "femenino", "mujer"}:
        return "F"
    if g in {"m", "masculino", "hombre"}:
        return "M"
    return "?"

def asignar_grupo(nombre: str, genero: str) -> str:
    if not nombre:
        return "B"
    first = nombre.strip().upper()[0]
    g = definir_genero(genero)
    if g == "F" and first < 'M':
        return "A"
    if g == "M" and first > 'N':
        return "A"
    return "B"

def main():
    nombre = input("Tu nombre: ").strip()
    genero = input("Género (M/F): ").strip()
    grupo = asignar_grupo(nombre, genero)
    print(f"Asignación: Grupo {grupo}")

if __name__ == "__main__":
    main()
