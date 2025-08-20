-- Problema 5: Comprobador de obligación fiscal según rango del IVA Colombia 2025

module Problema5 (obligadoPorIVA, clasificarIngresoIVA) where

-- Clasifica el ingreso en categoría de IVA: "0%", "5%" o "19%"
clasificarIngresoIVA :: (Ord a, Num a) => a -> String
clasificarIngresoIVA ingreso
  | ingreso < 1000 = "0%"   -- exento
  | ingreso < 5000 = "5%"   -- tarifa reducida
  | otherwise      = "19%"  -- tarifa general

-- Determina obligación: mayor de edad y en tarifa general (19%)
obligadoPorIVA :: (Ord a, Num a) => Int -> a -> Bool
obligadoPorIVA edad ingreso =
  edad >= 18 && clasificarIngresoIVA ingreso == "19%"
