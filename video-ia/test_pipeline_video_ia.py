import unittest
from pipeline_video_ia import plano_video, ETAPAS


class TestPipeline(unittest.TestCase):
    def test_plano(self):
        p = plano_video("a.mp4")
        self.assertEqual(p["formato"], "1080x1920")
        self.assertIn("revisar_legenda", p["etapas"])
        self.assertEqual(len(ETAPAS), 5)

    def test_vazio(self):
        with self.assertRaises(ValueError):
            plano_video("  ")


if __name__ == "__main__":
    unittest.main()
