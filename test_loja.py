import unittest
from loja import calcular_total


class TestCalcularTotal(unittest.TestCase):

    def test_premium_com_desconto(self):
        self.assertEqual(calcular_total(250, "premium"), 225.00)

    def test_comum_com_desconto(self):
        self.assertEqual(calcular_total(300, "comum"), 285.00)

    # Acrescente testes para:
    
    # - compra premium exatamente em R$ 200,00
    def test_premium_exatamente_200(self):
        self.assertEqual(calcular_total(200, "premium"), 200.00)
        
    # - compra premium abaixo do limite
    def test_premium_abaixo_do_limite(self):
        self.assertEqual(calcular_total(100, "premium"), 100.00)
        
    # - compra comum abaixo do limite
    def test_comum_abaixo_do_limite(self):
            self.assertEqual(calcular_total(220, "comum"), 220.00)
            
    # - valor zero ou negativo
    def test_valor_zero(self):
        with self.assertRaises(ValueError):
           calcular_total(0, "comum")
        
    # - tipo de cliente inválido
    def test_tipo_cliente_invalido(self):
        with self.assertRaises(ValueError):
            calcular_total(600, "gold")

if __name__ == "__main__":
    unittest.main()