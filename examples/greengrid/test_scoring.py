import unittest

from scoring import Portfolio, load_sample, score_portfolio


class ScorecardTest(unittest.TestCase):
    def test_duplicate_ids_do_not_count_twice(self):
        site = load_sample().sites[0]
        with self.assertRaisesRegex(ValueError, "Duplicate site ID"):
            Portfolio(sites=[site, site])

    def test_published_portfolio(self):
        result = score_portfolio(load_sample())
        self.assertEqual(result["summary"]["avgScore"], 60)
        self.assertEqual(result["summary"]["worst"]["city"], "Warsaw")
        self.assertEqual(
            [(s["city"], s["greenScore"], s["tier"]) for s in result["sites"]],
            [
                ("Helsinki", 80, "A"),
                ("Lisbon", 74, "B"),
                ("Munich", 71, "B"),
                ("Dublin", 56, "B"),
                ("Warsaw", 19, "C"),
            ],
        )
