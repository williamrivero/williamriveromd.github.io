"""No network: a formulation number in the generic name must match the foreign monograph (finding 16)."""
import unittest
import fetch_eu_smpc as eu

class FormulationTests(unittest.TestCase):
    def dpd(self, rows):
        d = eu.DPD.__new__(eu.DPD); d.drugs = {}; d.ings = {}; d.comp = {}; d.route = {}; d.by_word = {}
        for c, brand, din, ing in rows:
            d.drugs[c] = {"brand": brand, "din": din}; d.ings[c] = [ing]; d.route[c] = ["intravenous"]
            for w in eu.sub_tokens(ing):
                if w not in eu.SALT_WORDS: d.by_word.setdefault(w, set()).add(c)
        return d
    HES = [("1", "VOLULYTE", "02357291", "HYDROXYETHYL STARCH"), ("2", "VOLUVEN", "02278057", "HYDROXYETHYL STARCH 130/0.4"),
           ("3", "FICTIONAL HES", "0", "HYDROXYETHYL STARCH")]
    def names(self, q, rows): return [x["product"] for x in self.dpd(rows).find([q], {})]
    def test_200_05_gets_no_130_04_product(self): self.assertEqual(self.names("hydroxyethyl starch 200 0 5", self.HES), [])
    def test_130_04_keeps_its_products(self): self.assertEqual(self.names("hydroxyethyl starch 130 0 4", self.HES), ["VOLULYTE", "VOLUVEN"])
    def test_numbers_inside_names_are_not_formulations(self):
        self.assertEqual(eu.formulation_numbers("interferon alfa-2b vitamin d3 2,4-dichlorobenzyl alcohol"), set())
        self.assertEqual(eu.formulation_numbers("biphasic insulin aspart 30"), {"30"})
if __name__ == "__main__": unittest.main()
