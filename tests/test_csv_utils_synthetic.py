import csv
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "scripts")
)

from csv_utils import read_csv, unique_headers


class CSVUtilsTests(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "sample.csv"

    def write_csv(self, content, encoding="utf-8"):
        self.path.write_text(
            content,
            encoding=encoding
        )

    def test_unique_headers(self):
        headers = ["id", "name", "decision"]

        self.assertEqual(
            unique_headers(headers),
            headers
        )

    def test_duplicate_headers(self):
        self.assertEqual(
            unique_headers(["name", "name", "decision"]),
            ["name__col01", "name__col02", "decision"]
        )

    def test_multiple_duplicate_groups(self):
        self.assertEqual(
            unique_headers(["a", "b", "a", "b"]),
            ["a__col01", "b__col02", "a__col03", "b__col04"]
        )

    def test_existing_header_collision(self):
        headers = ["a", "a", "a__col01"]

        self.assertEqual(
            unique_headers(headers),
            ["a__col01__1", "a__col02", "a__col01"]
        )

    def test_preserve_duplicate_values(self):
        self.write_csv(
            "institution;institution;decision\n"
            "Original variant;Canonical name;APPROVED\n"
        )

        rows = read_csv(self.path)

        self.assertEqual(
            rows,
            [{
                "institution__col01": "Original variant",
                "institution__col02": "Canonical name",
                "decision": "APPROVED"
            }]
        )

    def test_unique_header_compatibility(self):
        self.write_csv(
            "id;name;decision\n"
            "1;Example;APPROVED\n"
            "2;;PENDING\n"
        )

        with self.path.open(
            encoding="utf-8",
            newline=""
        ) as handle:

            expected = list(
                csv.DictReader(handle, delimiter=";")
            )

        self.assertEqual(
            read_csv(self.path),
            expected
        )

    def test_unicode_and_bom(self):
        self.write_csv(
            "instituição;instituição\n"
            "Universidade de São Paulo;USP\n",
            encoding="utf-8-sig"
        )

        self.assertEqual(
            read_csv(self.path)[0],
            {
                "instituição__col01":
                    "Universidade de São Paulo",

                "instituição__col02":
                    "USP"
            }
        )

    def test_empty_values(self):
        self.write_csv(
            "a;a;b\n"
            ";value;\n"
        )

        self.assertEqual(
            read_csv(self.path)[0],
            {
                "a__col01": "",
                "a__col02": "value",
                "b": ""
            }
        )

    def test_short_record_rejected(self):
        self.write_csv(
            "a;a;b\n"
            "1;2\n"
        )

        with self.assertRaises(ValueError):
            read_csv(self.path)

    def test_long_record_rejected(self):
        self.write_csv(
            "a;a;b\n"
            "1;2;3;4\n"
        )

        with self.assertRaises(ValueError):
            read_csv(self.path)

    def test_quoted_multiline_values(self):
        self.write_csv(
            'a;a\n'
            '"first;value";"second\nvalue"\n'
        )

        self.assertEqual(
            read_csv(self.path)[0],
            {
                "a__col01": "first;value",
                "a__col02": "second\nvalue"
            }
        )

    def test_comma_delimiter(self):
        self.write_csv(
            "a,a,b\n"
            "1,2,3\n"
        )

        self.assertEqual(
            read_csv(self.path, delimiter=",")[0],
            {
                "a__col01": "1",
                "a__col02": "2",
                "b": "3"
            }
        )

    def test_blank_records(self):
        self.write_csv(
            "a;a\n"
            "\n"
            "1;2\n"
            "\n"
        )

        self.assertEqual(
            read_csv(self.path),
            [{
                "a__col01": "1",
                "a__col02": "2"
            }]
        )


if __name__ == "__main__":
    unittest.main()
