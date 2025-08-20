# Problema 2: Verificación de contraseña 
# Entra: contraseña guardada (constante) y entrada del usuario
# Sale: mensaje indicando si coinciden (sin distinguir mayúsculas/minúsculas)

contrasena_guardada = "Segura123"

def normalize(s: str) -> str:
    # Normaliza eliminando espacios al inicio/fin y usando casefold para robustez unicode
    return s.strip().casefold()

def main():
    usuario = input("Escribe la contraseña: ")
    if normalize(usuario) == normalize(contrasena_guardada):
        print("Las contraseñas coinciden.")
    else:
        print("Las contraseñas NO coinciden.")

if __name__ == "__main__":
    main()
