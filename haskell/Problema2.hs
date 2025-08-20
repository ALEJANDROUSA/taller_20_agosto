-- Problema 2: Verificación de contraseña 
-- Uso en GHCi:
-- > :load Problema2
-- > verificarContrasena "Segura123" "segura123"   -- True

module Problema2 (verificarContrasena) where
import Data.Char (toLower)

-- Convierte a minúsculas y elimina espacios innecesarios
ajustarCadena :: String -> String
ajustarCadena = map toLower . recortar
  where
    recortar = f . f
      where f = reverse . dropWhile (== ' ')

-- Compara la contraseña almacenada con la ingresada
verificarContrasena :: String -> String -> Bool
verificarContrasena almacenada ingresada = ajustarCadena almacenada == ajustarCadena ingresada

