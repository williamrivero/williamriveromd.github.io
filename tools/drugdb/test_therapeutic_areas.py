"""Regression tests: Drug Index therapeutic-area keyword rules and dosage-form groups (Dec 1 2026 filing bugs).

Run: python3 tools/drugdb/test_therapeutic_areas.py
"""
import importlib.util
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))   # the generator imports repo-root helpers (patch_site_nav, ...)


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


TA = _load("therapeutic_areas", REPO / "tools" / "drugdb" / "therapeutic_areas.py")
GEN = _load("generate_drug_pages", REPO / "generate_drug_pages.py")


def area(c, cl=(), f=("tablet",), s="x", n="X"):
    return TA.assign({"s": s, "n": n, "c": c, "cl": list(cl), "f": list(f)})[0]


class AreaRuleTests(unittest.TestCase):
    def test_mineralocorticoid_is_not_a_mineral(self):
        self.assertEqual(area("Nonsteroidal mineralocorticoid-receptor antagonist", n="Finerenone"), TA.CV)
        self.assertEqual(area("Vitamins and minerals"), TA.NUTR)
        self.assertEqual(area("Mineral/Vitamin"), TA.NUTR)

    def test_xanthine_oxidase_is_gout_not_respiratory(self):
        self.assertEqual(area("Xanthine oxidase inhibitor", n="Allopurinol"), TA.MSK)
        self.assertEqual(area("Methylxanthine", ["Bronchodilator"], n="Theophylline"), TA.RESP)
        self.assertEqual(area("Bronchodilator (xanthine)", n="Doxofylline"), TA.RESP)

    def test_insulinotropic_is_not_inotropic(self):
        self.assertEqual(area("Glucose-dependent insulinotropic polypeptide receptor agonist",
                              ["GLP-1 Receptor Agonist"], f=("injection",), n="Tirzepatide"), TA.ENDO)
        self.assertEqual(area("Inotropic agent", f=("injection",)), TA.ANES)

    def test_tonic_and_sympathomimetic_substrings(self):
        self.assertEqual(area("Metabolic cardiotonic", f=("capsule",)), TA.CV)
        self.assertEqual(area("Uterotonic (prostaglandin)", f=("injection",)), TA.WOMEN)
        self.assertEqual(area("Neurotonic"), TA.NUTR)
        self.assertNotEqual(area("Parasympathomimetic", f=("capsule",)), TA.ANES)

    def test_pinned_generics(self):
        self.assertEqual(area("Bone metabolism regulators", f=("capsule",), s="alfacalcidol"), TA.NUTR)
        self.assertEqual(area("Urinary analgesic and anesthetic", f=("capsule",), s="pentosan-polysulfate"), TA.WOMEN)
        self.assertEqual(area("Parasympathomimetic", f=("capsule",), s="choline-alfoscerate"), TA.NEURO)

    def test_capsule_vitamin_d_is_not_dermatology(self):
        self.assertEqual(area("Vitamin D3 analog", f=("capsule",), n="Calcitriol"), TA.NUTR)


class FormGroupTests(unittest.TestCase):
    def test_soft_gelatin_capsules_are_capsules(self):
        for t in ["0.25 mcg Softgel Capsule", "1 g Soft Gelatin Capsule", "100 mg Soft Gel Capsule",
                  "200 mg Oral Soft-gel Capsule", "250 mg Hard Gelatin Capsule", "400 I.U. Softgel Capsule"]:
            with self.subTest(t=t):
                self.assertEqual(GEN.form_group(t), "capsule")

    def test_vaginal_soft_capsule_is_local(self):
        self.assertEqual(GEN.form_group("200 mg Vaginal Soft Gel Capsule"), "suppository")

    def test_real_topical_forms(self):
        for t in ["5 mg/g Gel", "8% w/w Vaginal Gel", "1% Emulgel", "0.05% Cream", "Lotion", "1% w/w Ointment"]:
            with self.subTest(t=t):
                self.assertEqual(GEN.form_group(t), "topical")

    def test_ear_needs_a_whole_word(self):
        self.assertEqual(GEN.form_group("Ear Drops"), "eye/ear/nose")
        self.assertEqual(GEN.form_group("Otic Solution"), "eye/ear/nose")
        self.assertEqual(GEN.form_group("Chewable Tablet (Spearmint)"), "tablet")

    def test_route_pin(self):
        p = {"registration_number": "DR-XY43179", "dosage_strength_form": "100 mg/100 mg Softgel Capsule"}
        self.assertIn("vaginal", GEN.route_form(p))
        self.assertTrue(GEN.NX_LOCAL.search(GEN.route_form(p)))


if __name__ == "__main__":
    unittest.main()
