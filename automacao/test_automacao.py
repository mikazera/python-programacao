#!/usr/bin/env python3
"""Testes da automação — rodar: python3 -m unittest test_automacao -v"""
import tempfile
import unittest
from datetime import date
from pathlib import Path

import diagnostico_kaggle as diag
import fila_projetos_2027 as fila
import registro_diario as reg


class TestDiagnostico(unittest.TestCase):
    def test_mede_de_verdade(self):
        d = diag.diagnostico()
        self.assertGreaterEqual(d["nucleos_cpu_logicos"], 1)
        self.assertGreater(d["disco_total_gib"], 0)
        self.assertIn("330 GB é RAM", d["limites_kaggle_referencia"]["aviso"])
        self.assertIn("Diagnóstico", diag.para_markdown(d))


class TestRegistroDiario(unittest.TestCase):
    def test_cria_e_acrescenta_no_mesmo_dia(self):
        with tempfile.TemporaryDirectory() as tmp:
            pasta = Path(tmp)
            arq = reg.registrar("rodei diagnóstico", "Kaggle", "pix=0",
                                dia=date(2026, 12, 30), pasta=pasta)
            reg.registrar("segunda nota", dia=date(2026, 12, 30), pasta=pasta)
            texto = arq.read_text(encoding="utf-8")
            self.assertEqual(arq.name, "2026-12-30.md")
            self.assertIn("rodei diagnóstico", texto)
            self.assertIn("segunda nota", texto)
            self.assertEqual(texto.count("# Progresso real"), 1)


class TestFila2027(unittest.TestCase):
    def test_fila_inicial_e_proximo(self):
        with tempfile.TemporaryDirectory() as tmp:
            arq = Path(tmp) / "fila.json"
            itens = fila.carregar(arq)
            self.assertGreaterEqual(len(itens), 5)
            self.assertIn("Vídeo Campeão", fila.proximo(itens)["projeto"])
            itens[0]["status"] = "concluído"
            fila.salvar(itens, arq)
            self.assertIn("Perfil Campeão",
                          fila.proximo(fila.carregar(arq))["projeto"])


if __name__ == "__main__":
    unittest.main()
