import unittest
from jsonl_check import validate


class CheckTests(unittest.TestCase):
    def test_valid_and_blank(self):
        self.assertEqual(validate(["{\"id\": null}"," ", "{}"])["records_checked"], 2)

    def test_missing(self):
        report = validate(["", "{}"], ["id"])
        self.assertEqual(report["errors"][0]["line"], 2)
        self.assertIn("id", report["errors"][0]["message"])

    def test_duplicate_nested(self):
        self.assertFalse(validate(['{"x":{"k":1,"k":2}}'])["valid"])

    def test_nonfinite(self):
        for data in ['{"x":NaN}', '{"x":1e500}']:
            with self.subTest(data=data):
                self.assertFalse(validate([data])["valid"])

    def test_invalid_and_nonobject(self):
        self.assertEqual(len(validate(["not json", "[1]"])["errors"]), 2)


if __name__ == "__main__":
    unittest.main()
