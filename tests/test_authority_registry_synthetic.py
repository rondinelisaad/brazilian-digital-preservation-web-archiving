import csv
import json
import sys
import tempfile
import unittest

from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "scripts")
)

from verify_authority_registry import verify_registry


class AuthorityRegistryTests(unittest.TestCase):

    def setUp(self):

        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)

        self.root = Path(self.temp.name)
        self.sources = self.root / "sources"
        self.sources.mkdir()

        self.source = self.sources / "autoridade_teste.csv"
        self.registry = self.root / "authority_registry.csv"

        self.headers = [
            "instituicao",
            "instituicao",
            "decisao"
        ]

        self.values = [
            "Universidade de São Paulo",
            "USP",
            "APROVADO"
        ]

        self.original = {
            "instituicao__col01": self.values[0],
            "instituicao__col02": self.values[1],
            "decisao": self.values[2]
        }

        self.write_source(
            self.headers,
            [self.values]
        )

        self.rows = [{
            "fonte": self.source.name,
            "registro": "1",
            "decisao": "APROVADO",
            "original": json.dumps(
                self.original,
                ensure_ascii=False
            )
        }]

    def write_source(self, headers, rows):

        with self.source.open(
            "w",
            encoding="utf-8-sig",
            newline=""
        ) as f:

            writer = csv.writer(f, delimiter=";")
            writer.writerow(headers)
            writer.writerows(rows)

    def write_registry(self, rows):

        with self.registry.open(
            "w",
            encoding="utf-8-sig",
            newline=""
        ) as f:

            writer = csv.DictWriter(
                f,
                fieldnames=[
                    "fonte",
                    "registro",
                    "decisao",
                    "original"
                ],
                delimiter=";"
            )

            writer.writeheader()
            writer.writerows(rows)

    def verify(self):

        self.write_registry(self.rows)

        with redirect_stdout(StringIO()):
            return verify_registry(
                self.sources,
                self.registry
            )

    def replace_original(self, original):

        self.rows[0]["original"] = json.dumps(
            original,
            ensure_ascii=False
        )

    def test_valid_registry(self):

        result = self.verify()

        self.assertEqual(
            result["RECORDS_VERIFIED"], 1
        )

        self.assertEqual(
            result["FIELDS_VERIFIED"], 3
        )

    def test_overwritten_duplicate_rejected(self):

        self.replace_original({
            "instituicao": "USP",
            "decisao": "APROVADO"
        })

        with self.assertRaises(ValueError):
            self.verify()

    def test_missing_field_rejected(self):

        del self.original["instituicao__col01"]
        self.replace_original(self.original)

        with self.assertRaises(ValueError):
            self.verify()

    def test_changed_value_rejected(self):

        self.original["instituicao__col01"] = "Outra instituição"
        self.replace_original(self.original)

        with self.assertRaises(ValueError):
            self.verify()

    def test_swapped_columns_rejected(self):

        a = "instituicao__col01"
        b = "instituicao__col02"

        self.original[a], self.original[b] = (
            self.original[b],
            self.original[a]
        )

        self.replace_original(self.original)

        with self.assertRaises(ValueError):
            self.verify()

    def test_missing_record_rejected(self):

        self.rows = []

        with self.assertRaises(ValueError):
            self.verify()

    def test_extra_record_rejected(self):

        extra = dict(self.rows[0])
        extra["registro"] = "2"
        self.rows.append(extra)

        with self.assertRaises(ValueError):
            self.verify()

    def test_duplicate_record_rejected(self):

        self.rows.append(dict(self.rows[0]))

        with self.assertRaises(ValueError):
            self.verify()

    def test_changed_decision_rejected(self):

        self.rows[0]["decisao"] = "CORRIGIDO"

        with self.assertRaises(ValueError):
            self.verify()

    def test_unexpected_field_rejected(self):

        self.original["unexpected"] = "value"
        self.replace_original(self.original)

        with self.assertRaises(ValueError):
            self.verify()

    def test_invalid_json_rejected(self):

        self.rows[0]["original"] = "{invalid"

        with self.assertRaises(ValueError):
            self.verify()

    def test_invalid_source_width_rejected(self):

        self.write_source(
            self.headers,
            [["USP", "APROVADO"]]
        )

        with self.assertRaises(ValueError):
            self.verify()

    def test_equal_duplicate_values_preserved(self):

        self.values[0] = "USP"
        self.original["instituicao__col01"] = "USP"

        self.write_source(
            self.headers,
            [self.values]
        )

        self.replace_original(self.original)

        result = self.verify()

        self.assertEqual(
            result["FIELDS_VERIFIED"], 3
        )


if __name__ == "__main__":
    unittest.main()
