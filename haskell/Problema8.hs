-- Problema 8: Precios de Arcade 
-- Supuestos:
--   0-3 años: 0; 4-12 años: 5000; 13-64 años: 12000; 65+ años: 7000
-- Uso en GHCi:
-- > :load Problema8
-- > precioEntrada 10   -- 5000

module Problema8 (precioEntrada) where

precioEntrada :: Int -> Integer
precioEntrada edad
  | edad <= 3  = 0
  | edad <= 12 = 5000
  | edad <= 64 = 12000
  | otherwise  = 7000

