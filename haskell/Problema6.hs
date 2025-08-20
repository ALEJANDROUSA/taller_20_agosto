-- Problema 6: Asignación grupal 
-- Regla asumida (documentada):
--  Grupo A: mujeres con nombre < "M*" o hombres con nombre > "N*"
--  En otro caso → Grupo B
-- Uso en GHCi:
-- > :load Problema6
-- > asignarGrupo "Ana" "F"     -- "A"
-- > asignarGrupo "Pedro" "M"   -- "A" si 'P' > 'N'

module Problema6 (asignarGrupo) where
import Data.Char (toUpper)

normalizarGenero :: String -> Char
normalizarGenero genero =
  case map toUpper genero of
    "F" -> 'F'
    "FEMENINO" -> 'F'
    "MUJER" -> 'F'
    "M" -> 'M'
    "MASCULINO" -> 'M'
    "HOMBRE" -> 'M'
    _   -> '?'

asignarGrupo :: String -> String -> String
asignarGrupo nombre genero
  | null nombre = "B"
  | g == 'F' && primera < 'M' = "A"
  | g == 'M' && primera > 'N' = "A"
  | otherwise = "B"
  where
    g = normalizarGenero genero
    primera = toUpper (head nombre)

