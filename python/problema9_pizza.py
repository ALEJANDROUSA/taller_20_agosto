# Problema 9: Pedido de pizza 
# Supuestos (clásicos y ajustables):
# - Base: mozzarella y tomate
# - Vegetarianas: pimiento, tofu
# - No vegetarianas: peperoni, jamón, salmón

ING_VEG = ["pimiento", "tofu"]
ING_NOVEG = ["peperoni", "jamón", "salmón"]
ING_BASE = ["mozzarella", "tomate"]

def si_o_no(prompt):
    while True:
        s = input(prompt).strip().lower()
        if s in {"si", "sí", "s", "y", "yes"}:
            return True
        if s in {"no", "n"}:
            return False
        print("Responde sí/no.")

def elegir_ing(options):
    print("Elige un ingrediente adicional:")
    for i, opt in enumerate(options, 1):
        print(f"  {i}. {opt}")
    while True:
        raw = input("Opción (número): ").strip()
        if raw.isdigit():
            idx = int(raw)
            if 1 <= idx <= len(options):
                return options[idx-1]
        print("Opción inválida. Intenta de nuevo.")

def main():
    vegetarian = si_o_no("¿Quieres pizza vegetariana? (sí/no): ")
    if vegetarian:
        options = ING_VEG
        tipo = "vegetariana"
    else:
        options = ING_NOVEG
        tipo = "no vegetariana"
    extra = elegir_ing(options)
    ingredientes = ING_BASE + [extra]
    print(f"Pedido: Pizza {tipo} con {', '.join(ingredientes)}.")

if __name__ == "__main__":
    main()
