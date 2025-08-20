-- Problema 9: Pedido de pizza 
-- Conjunto de ingredientes asumidos (documentados).
-- Uso en GHCi:
-- > :load Problema9
-- > armarPizza True "tofu"      -- ("vegetariana","mozzarella,tomate,tofu")

module Problema9 (armarPizza) where
import Data.List (intercalate)
import Data.Char (toLower)

ingredientesVeg :: [String]
ingredientesVeg = ["pimiento","tofu"]

ingredientesNoVeg :: [String]
ingredientesNoVeg = ["peperoni","jamón","salmón"]

ingredientesBase :: [String]
ingredientesBase = ["mozzarella","tomate"]

aMinusculas :: String -> String
aMinusculas = map toLower

armarPizza :: Bool -> String -> (String, String)
armarPizza vegetariana extra
  | vegetariana && aMinusculas extra `elem` map aMinusculas ingredientesVeg =
      ("vegetariana", intercalate "," (ingredientesBase ++ [extra]))
  | not vegetariana && aMinusculas extra `elem` map aMinusculas ingredientesNoVeg =
      ("no vegetariana", intercalate "," (ingredientesBase ++ [extra]))
  | otherwise = ("ingrediente inválido", intercalate "," ingredientesBase)
