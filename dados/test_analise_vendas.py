import unittest
from analise_vendas import resumo_vendas, crescimento_percentual


class TestAnaliseVendas(unittest.TestCase):
    def test_resumo(self):
        r = resumo_vendas([45.0, 49.9, 29.9])
        self.assertEqual(r["quantidade"], 3)
        self.assertEqual(r["total"], 124.8)
        self.assertEqual(r["maior"], 49.9)

    def test_vazio(self):
        self.assertEqual(resumo_vendas([])["total"], 0.0)

    def test_crescimento(self):
        self.assertEqual(crescimento_percentual(100, 110), 10.0)
        self.assertEqual(crescimento_percentual(0, 10), 0.0)


if __name__ == "__main__":
    unittest.main()
