import unittest
from formulations import product_formulation, routes_of, label_scope, matching_reference, formulation_groups, render_formulations


def product(form="1% w/v (10 mg / mL) Ear Drops", **extra):
    return dict({"ingredients": ["clotrimazole"], "brand_name": "Candiva", "registration_number": "DRP-8326",
                 "dosage_strength_form": form}, **extra)


def cream_label():
    return {"label": {"route": ["TOPICAL"], "forms": ["topical"], "brand_name": "Clotrimazole"},
            "sections": {"dosage_forms_and_strengths": "Clotrimazole cream 1%."}}


class FormulationTests(unittest.TestCase):
    def test_candiva_strength_parentheses_and_identity(self):
        got = product_formulation(product())
        self.assertEqual(got["strength"], "1% w/v (10 mg / mL)")
        self.assertEqual(got["raw_form"], "Ear Drops")
        self.assertEqual(got["form"], "ear drops")
        self.assertEqual(got["routes"], ["otic"])
        self.assertNotIn("verified_at", got["provenance"])
        self.assertIn("registration_number=DRP-8326", got["provenance"]["url"])
        self.assertEqual(got["key"], product_formulation(product("1%w/v (10mg/mL) Ear Drops"))["key"])

    def test_unknown_routes_are_not_guessed(self):
        for form in ("Drops", "Solution", "Powder", "3 mg/mL"):
            self.assertEqual(routes_of(form), ["unknown"])
        self.assertEqual(routes_of("Vaginal Capsule"), ["vaginal"])

    def test_combined_routes_are_preserved(self):
        self.assertEqual(routes_of("Ophthalmic & Otic Suspension"), ["ophthalmic", "otic"])
        combined = product_formulation(product("3 mg/mL Ophthalmic & Otic Suspension"))
        self.assertFalse(matching_reference(combined, {"label": {"route": ["OPHTHALMIC"], "forms": ["suspension"]}}))

    def test_cream_does_not_cover_ear_drops(self):
        lab = cream_label()
        self.assertEqual(label_scope(lab)["forms"], ["cream"])
        self.assertFalse(matching_reference(product_formulation(product()), lab))
        self.assertTrue(matching_reference(product_formulation(product("10mg/g Cream")), lab))

    def test_exact_otic_reference_and_missing_form(self):
        ear = product_formulation(product())
        self.assertTrue(matching_reference(ear, {"label": {"route": ["AURICULAR (OTIC)"], "forms": ["ear drops"]}}))
        self.assertFalse(matching_reference(ear, {"label": {"route": ["AURICULAR (OTIC)"], "forms": ["solution"]}}))
        self.assertTrue(matching_reference(product_formulation(product("3 mg/mL Otic Solution (Ear Drops)")),
                                          {"label": {"route": ["AURICULAR (OTIC)"], "forms": ["solution"]}}))
        self.assertFalse(matching_reference(product_formulation(product("3 mg/mL Otic Suspension (Ear Drops)")),
                                           {"label": {"route": ["AURICULAR (OTIC)"], "forms": ["solution"]}}))
        self.assertFalse(matching_reference(ear, {"label": {"route": ["AURICULAR (OTIC)"]}}))

    def test_specific_routes_never_collapse_to_injection_or_oral(self):
        self.assertEqual(routes_of("Solution for Injection (I.V./I.M.)"), ["intramuscular", "intravenous"])
        self.assertEqual(routes_of("Intrathecal Solution"), ["intrathecal"])
        self.assertEqual(routes_of("Intravitreal Injection"), ["intravitreal"])
        self.assertEqual(routes_of("Sublingual Tablet"), ["sublingual"])
        self.assertEqual(routes_of("Buccal Tablet"), ["buccal"])
        self.assertFalse(matching_reference(product_formulation(product("5 mg Intrathecal Solution")),
                                           {"label": {"route": ["INTRAVENOUS"], "forms": ["solution"]}}))
        self.assertFalse(matching_reference(product_formulation(product("5 mg Sublingual Tablet")),
                                           {"label": {"route": ["ORAL"], "forms": ["tablet"]}}))
        self.assertFalse(matching_reference(product_formulation(product("5 mg Solution for Injection")),
                                           {"label": {"route": ["INTRAVENOUS"], "forms": ["solution"]}}))

    def test_description_comparators_cannot_establish_form(self):
        label = {"label": {"route": ["TOPICAL"]}, "sections": {"description": "Unlike the cream comparator, this product..."}}
        self.assertFalse(matching_reference(product_formulation(product("1% Cream")), label))

    def test_explicit_product_indication_can_establish_form(self):
        label = {"label": {"route": ["TOPICAL"], "generic_name": "Clotrimazole"},
                 "sections": {"indications_and_usage": "INDICATIONS AND USAGE Clotrimazole cream USP is indicated for topical treatment."}}
        self.assertEqual(label_scope(label)["forms"], ["cream"])
        label["sections"]["indications_and_usage"] = "Other comparator cream is indicated for a different use."
        self.assertEqual(label_scope(label)["forms"], [])

    def test_provenance_only_displays_stored_timestamp_and_missing_insert(self):
        rendered = render_formulations([product(source={"retrieved_at": "2026-12-02T10:00:00+08:00"})])
        self.assertIn("Source retrieved: 2026-12-02T10:00:00+08:00", rendered)
        self.assertIn("Philippine package insert not linked in the imported record", rendered)
        self.assertNotIn("Verified:", rendered)

    def test_separate_input_fields_and_no_strength_equivalence_guess(self):
        row = product("", dosage_strength="10 mg/mL", dosage_form="Ear Drops")
        got = product_formulation(row)
        self.assertEqual(got["strength"], "10 mg/mL")
        self.assertNotEqual(got["key"], product_formulation(product())["key"])

    def test_group_identity_preserves_strength_and_release(self):
        rows = [product("10 mg Tablet"), product("20 mg Tablet"), product("10 mg Extended-Release Tablet")]
        self.assertEqual(len(formulation_groups(rows)), 3)

    def test_render_candiva_unmatched_and_escape(self):
        rendered = render_formulations([product(brand_name="Candiva <script>")], cream_label())
        self.assertIn("Otic · ear drops", rendered)
        self.assertIn(' open><summary>', rendered)
        self.assertIn("No applicable route-and-form prescribing guidance", rendered)
        self.assertIn("Candiva &lt;script&gt;", rendered)
        self.assertIn("DRP-8326", rendered)
        self.assertNotIn("<script>", rendered)
        self.assertNotIn("matches the route and form", rendered)

    def test_non_otic_details_start_collapsed(self):
        rendered = render_formulations([product("10mg/g Cream")], cream_label())
        self.assertIn("<details", rendered)
        self.assertNotIn(' open><summary>', rendered)


class SpecificRouteRegressionTests(unittest.TestCase):
    def test_release_label_cannot_cover_plain_tablet(self):
        label = {"label": {"route": ["ORAL"], "forms": ["oral_er"]},
                 "sections": {"dosage_forms_and_strengths": "Extended-release tablets: 10 mg."}}
        plain = product_formulation(product("10 mg Tablet"))
        extended = product_formulation(product("10 mg Extended-Release Tablet"))
        self.assertEqual(label_scope(label)["forms"], ["extended-release tablet"])
        self.assertFalse(matching_reference(plain, label))
        self.assertTrue(matching_reference(extended, label))
        label["label"]["forms"] = ["tablet"]
        self.assertFalse(matching_reference(plain, label))
        self.assertTrue(matching_reference(extended, label))
        label["label"]["forms"] = ["extended-release tablet"]
        self.assertEqual(label_scope(label)["forms"], ["extended-release tablet"])

    def test_enteric_coating_and_compound_modifiers_remain_distinct(self):
        label = {"label": {"route": ["ORAL"], "forms": ["oral_solid"]},
                 "sections": {"dosage_forms_and_strengths": "Enteric-coated tablets: 10 mg."}}
        plain = product_formulation(product("10 mg Tablet"))
        coated = product_formulation(product("10 mg Enteric-Coated Tablet"))
        self.assertFalse(matching_reference(plain, label))
        self.assertTrue(matching_reference(coated, label))
        label["sections"]["dosage_forms_and_strengths"] = "Delayed-release enteric-coated tablets: 10 mg."
        compound = product_formulation(product("10 mg Enteric-Coated Delayed-Release Tablet"))
        self.assertEqual(compound["form"], "delayed-release enteric-coated tablet")
        self.assertTrue(matching_reference(compound, label))
        self.assertFalse(matching_reference(coated, label))

    def test_plain_reference_cannot_cover_modified_release_product(self):
        label = {"label": {"route": ["ORAL"], "forms": ["tablet"]}}
        self.assertFalse(matching_reference(product_formulation(product("10 mg Extended-Release Tablet")), label))
        self.assertFalse(matching_reference(product_formulation(product("10 mg Enteric-Coated Tablet")), label))

    def test_vaginal_suppository_is_not_rectal(self):
        self.assertEqual(routes_of("Vaginal Suppository"), ["vaginal"])
        self.assertEqual(routes_of("Suppository"), ["unknown"])

    def test_parenthesized_form_does_not_leave_bracket_in_strength(self):
        product = product_formulation({"dosage_strength_form": "10 mg/g (1%) (Cream)", "generic_name": "clotrimazole"})
        self.assertEqual(product["strength"], "10 mg/g (1%)")
        self.assertEqual(product["form"], "cream")

class BroadReleaseMetadataTests(unittest.TestCase):
    def test_oral_er_metadata_never_covers_plain_tablets(self):
        label = {"label": {"route": ["ORAL"], "forms": ["oral_er"]},
                 "sections": {"dosage_forms_and_strengths": "Tablets: 10 mg"}}
        formulation = product_formulation({"dosage_strength_form": "10 mg Tablet"})
        self.assertFalse(matching_reference(formulation, label))

if __name__ == "__main__":
    unittest.main()
