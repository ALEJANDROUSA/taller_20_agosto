-- Problema 3: Calculadora de división 
-- Uso en GHCi:
-- > :load Problema3
-- > divisionSegura 10 2     -- Right 5.0
-- > divisionSegura 7 0      -- Left "División por cero"

module Problema3 (divisionSegura) where

divisionSegura :: (Eq a, Fractional a) -> a -> a -> Either String a
divisionSegura _ 0 = Left "División por cero"
divisionSegura x y = Right (x / y)
  where
    -- Nota: el patrón para y == 0 cubre el caso de error
    -- en otro caso retorna Right con el cociente
    -- Se requiere Fractional para realizar la división.

