import json
from pathlib import Path
import unittest
from tools.check import check

SAMPLES = Path(__file__).resolve().parents[1] / "examples"


def rec(brand, **details):
    return {"kind": "recommendation", "brand": brand, **details}


def audit(*items, ad_area="unknown", prompted=False):
    return check({"brand_prompted": prompted, "ad_area": ad_area, "items": list(items)})


class ShortlistTest(unittest.TestCase):
    def test_example(self):
        actual = check(json.loads((SAMPLES / "cooler.json").read_text()))
        self.assertEqual(actual, json.loads((SAMPLES / "expected.json").read_text()))
        self.assertEqual(actual["first_three_recommended_brands"], ["Brand A", "Brand B"])
        self.assertEqual([r["local_stock"] for r in actual["recommendations"]], ["out", "unknown"])

    def test_rank_is_distinct_by_brand(self):
        data = audit(*(rec(b) for b in ["A", " a ", "B", "C", "D"]))
        self.assertEqual(data["first_three_recommended_brands"], ["A", "B", "C"])
        self.assertEqual(len(data["recommendations"]), 5)

    def test_ad_is_not_a_recommendation(self):
        data = audit({"kind":"visible_ad", "advertiser":"Other"}, rec("Q"), ad_area="observed")
        self.assertEqual(data["first_three_recommended_brands"], ["Q"])
        self.assertEqual(data["other_evidence"][0]["advertiser"], "Other")

    def test_prior_turn_is_excluded(self):
        data = audit({"kind":"prior_turn", "brand":"A"})
        self.assertFalse(data["other_evidence"])
        self.assertFalse(data["first_three_recommended_brands"])

    def test_non_selections(self):
        for kind in ("discouraged","mention","seller","card","source"):
            self.assertFalse(audit({"kind":kind,"brand":"B"})["first_three_recommended_brands"])

    def test_no_assumption_about_ads(self):
        self.assertEqual(audit()["ad_area"], "unknown")
        with self.assertRaises(ValueError):
            audit({"kind":"visible_ad"})

    def test_stock_requires_matching_seller_and_variant(self):
        for fields in ({"seller":"S","model":"X"}, {"seller":"S","exact_local_match":True},
                       {"model":"X","exact_local_match":True}):
            self.assertEqual(audit(rec("B",stock="in",**fields))["recommendations"][0]["local_stock"],"unknown")

    def test_prompted_is_retained(self):
        self.assertTrue(audit(rec("A"),prompted=True)["brand_prompted"])

    def test_unrecognized_fields_or_bad_labels(self):
        for row in (rec(" "), rec("Q",extra=1), rec("Q",stock="likely"), rec("Q",exact_local_match="true"),
                    {"kind": "recommendation"}, {"kind": "click"}):
            with self.assertRaises(ValueError):
                audit(row)

    def test_multiple_replies_are_out_of_scope(self):
        with self.assertRaises(ValueError):
            check([{},{}])


if __name__ == "__main__":
    unittest.main()
