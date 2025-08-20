-- Problema 7: Evaluación de empleados 
-- Supuestos: puntaje ∈ {0.0, 0.4, >=0.6}; premio = puntaje * base
-- Uso en GHCi:
-- > :load Problema7
-- > evaluarEmpleado 0.4 2400000  
-- ("Aceptable",960000)

module Problema7 (evaluarEmpleado) where

evaluarEmpleado :: (Ord a, Fractional a, RealFrac a) => a -> Integer -> (String, Integer)
evaluarEmpleado puntaje base
  | puntaje == 0.0 = ("Inaceptable", 0)
  | puntaje == 0.4 = ("Aceptable", redondear (puntaje * convertir base))
  | puntaje >= 0.6 = ("Meritorio", redondear (puntaje * convertir base))
  | otherwise      = ("Puntuación inválida", 0)
  where
    redondear = round
    convertir = fromInteger

