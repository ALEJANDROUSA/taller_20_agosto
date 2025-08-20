# Taller: Paradigmas (Imperativo en Python / Declarativo en Haskell)

Este repositorio contiene **dos soluciones por problema** (Python y Haskell) para 9 problemas.
Cada archivo está **documentado** y preparado para probarse con entradas válidas y casos extremos razonables.

## Estructura

```
taller-paradigmas-haskell-python/
├─ python/
│  ├─ problema1_edad.py
│  ├─ problema2_contrasena.py
│  ├─ problema3_division.py
│  ├─ problema4_par_impar.py
│  ├─ problema5_impuestos.py
│  ├─ problema6_grupo.py
│  ├─ problema7_evaluacion.py
│  ├─ problema8_arcade.py
│  └─ problema9_pizza.py
├─ haskell/
│  ├─ Problema1.hs
│  ├─ Problema2.hs
│  ├─ Problema3.hs
│  ├─ Problema4.hs
│  ├─ Problema5.hs
│  ├─ Problema6.hs
│  ├─ Problema7.hs
│  ├─ Problema8.hs
│  └─ Problema9.hs
├─ .gitignore
└─ README.md
```

## Cómo correr (VS Code + terminal)

### Python (imperativo)
1. Instala Python 3.10+ (Windows/Mac/Linux). En VS Code, selecciona el intérprete de Python.
2. En terminal (desde la carpeta `python/`):
   ```bash
   python problema1_edad.py
   python problema2_contrasena.py
   python problema3_division.py
   python problema4_par_impar.py
   python problema5_impuestos.py
   python problema6_grupo.py
   python problema7_evaluacion.py
   python problema8_arcade.py
   python problema9_pizza.py
   ```
3. Cada script verifica entradas inválidas (por ejemplo, strings vacíos, no numéricos, negativos donde no aplica) y guía al usuario a reintentar.

### Haskell (declarativo)
1. Instala [GHCup](https://www.haskell.org/ghcup/) y asegúrate de tener `ghci` disponible.
2. Abre terminal en la carpeta `haskell/`.
3. Carga cada archivo y prueba las **funciones puras** en GHCi. Ejemplos:
   ```haskell
   ghci
   :load Problema1
   isAdult 20
   ageSummary 17

   :reload
   :load Problema3
   safeDiv 10 (2 :: Double)
   safeDiv 7 0
   ```
4. Estos archivos **no** implementan `main` (se pidió una función). Se probarán invocando funciones desde GHCi.

## Casos extremos contemplados

- **Entradas vacías / no numéricas** (Python): se validan y se solicita reintento.  
- **Negativos donde no aplica** (edad, ingresos): se rechazan.  
- **División por cero**: controlada por `try/except` (Python) o `Either` (Haskell).  
- **Mayúsculas/minúsculas y espacios**: normalización con `casefold` (Python) y `toLower` (Haskell).  
- **Selección de menús**: validación de índices.

## Suposiciones (documentadas y ajustables)

Algunos criterios **no estaban especificados** en el enunciado. Declaramos supuestos editables:

1. **Asignación grupal**:  
   - Grupo **A**: mujeres con nombre inicial `< 'M'` **o** hombres con nombre inicial `> 'N'`.  
   - Else: Grupo **B**.
2. **Evaluación de empleados** (clásico ejercicio de aula):  
   - Puntuaciones válidas: `0.0`, `0.4`, `>= 0.6`.  
   - Niveles: `0.0 → Inaceptable`, `0.4 → Aceptable`, `>=0.6 → Meritorio`.  
   - Recompensa = `puntuación * BASE`, con `BASE = 2'400,000` COP (editable).
3. **Precios de Arcade** (categorías de ejemplo):  
   - `0–3: $0`, `4–12: $5,000`, `13–64: $12,000`, `65+: $7,000`.
4. **Pizza**:  
   - Base: `mozzarella` y `tomate`.  
   - Vegetarianas: `pimiento`, `tofu`.  
   - No vegetarianas: `peperoni`, `jamón`, `salmón`.

## Buenas prácticas usadas

- Python: funciones auxiliares para validar entradas; `try/except`; separación de lógica y E/S; `if __name__ == "__main__": main()`
- Haskell: funciones **puras**; uso de `Either` para modelar errores; separación de normalización / lógica.
- Todos los archivos están comentados en español.



