-- Problema 4: Verificador par o impar 
-- Uso en GHCi:
-- > :load Problema4
-- > paridad 4       -- "Par"
-- > paridad 7       -- "Impar"

module Problema4 (paridad, esPar) where

esPar :: Integral a => a -> Bool
esPar n = n `mod` 2 == 0

paridad :: Integral a => a -> String
paridad n = if esPar n then "Par" else "Impar"
