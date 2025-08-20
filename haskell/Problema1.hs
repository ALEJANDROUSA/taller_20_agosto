-- Problema 1: Verificador de mayoría de edad 
-- Proporciona funciones puras; cargar en GHCi y probar:
-- > :load Problema1
-- > esMayorDeEdad 20        -- True
-- > resumenEdad 17          -- "Menor de edad (<18)."

module Problema1 (esMayorDeEdad, resumenEdad) where

esMayorDeEdad :: Int -> Bool
esMayorDeEdad edad = edad >= 18

resumenEdad :: Int -> String
resumenEdad edad
  | edad < 0        = "Edad inválida."
  | esMayorDeEdad edad = "Mayor de edad (18+)."
  | otherwise       = "Menor de edad (<18)."

