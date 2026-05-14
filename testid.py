import unittest
import loogika

class TestEelarveLoogika(unittest.TestCase):
    
    def setUp(self):
        self.andmed = [
            {"summa": 50.0, "kategooria": "Toit", "kirjeldus": "Pood", "tyyp": "kulu"},
            {"summa": 150.0, "kategooria": "Palk", "kirjeldus": "Töötasu", "tyyp": "tulu"},
            {"summa": 20.0, "kategooria": "Toit", "kirjeldus": "Kino", "tyyp": "kulu"}
        ]

    def test_summa_arvutamine(self):
        oodatud_tulemus = 80.0
        self.assertEqual(loogika.arvuta_summa(self.andmed), oodatud_tulemus)
        self.assertEqual(loogika.rekursiivne_summa(self.andmed), oodatud_tulemus)

    def test_arvuta_kategooriad(self):
        stat = loogika.arvuta_kategooriad(self.andmed)
        self.assertEqual(stat["Toit"], -70.0)
        self.assertEqual(stat["Palk"], 150.0)
        self.assertNotIn("Transport", stat)

    def test_sisendi_valideerimine(self):
        def puhasta_ja_kontrolli(sisend):
            try:
                s = float(sisend.strip().replace(",", "."))
                return s if s > 0 else -1.0
            except ValueError:
                return -1.0
                
        self.assertEqual(puhasta_ja_kontrolli(" 15,50 "), 15.5)
        self.assertEqual(puhasta_ja_kontrolli("-10"), -1.0)
        self.assertEqual(puhasta_ja_kontrolli("tere"), -1.0)

if __name__ == '__main__':
    unittest.main()