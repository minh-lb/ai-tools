import json
import tempfile
import unittest
from pathlib import Path

from validate import validate


class ValidateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()

    def check(self, kind, path, **kwargs):
        return validate(self.root, [{"id": "C1", "kind": kind, "path": path, **kwargs}])[0]["status"]

    def write(self, name, value):
        (self.root / name).write_text(json.dumps(value), encoding="utf-8")

    def test_reference(self):
        self.write("a.json", {})
        self.assertEqual(self.check("local_ref", "a.json"), "PASS")
        self.assertEqual(self.check("local_ref", "missing"), "FAIL")

    def test_fields(self):
        self.write("a.json", {"active": False, "count": 0})
        self.assertEqual(self.check("required_fields", "a.json", fields=["active", "count"]), "PASS")
        self.assertEqual(self.check("required_fields", "a.json", fields=["id"]), "FAIL")

    def test_ids(self):
        self.write("a.json", [{"id": "R1"}, {"id": "R2"}])
        self.assertEqual(self.check("unique_ids", "a.json", field="id"), "PASS")
        self.write("a.json", [{"id": "R1"}, {"id": "R1"}, {}])
        self.assertEqual(self.check("unique_ids", "a.json", field="id"), "FAIL")

    def test_bad_json(self):
        (self.root / "a.json").write_text('{"id":1,"id":2}', encoding="utf-8")
        self.assertEqual(self.check("required_fields", "a.json", fields=["id"]), "UNVERIFIED")
        self.assertEqual(self.check("required_fields", "missing", fields=["id"]), "UNVERIFIED")

    def test_wrong_shape(self):
        self.write("a.json", [])
        self.assertEqual(self.check("required_fields", "a.json", fields=["id"]), "FAIL")
        self.write("a.json", {})
        self.assertEqual(self.check("unique_ids", "a.json", field="id"), "FAIL")

    def test_path_escape(self):
        self.assertEqual(self.check("local_ref", "../outside"), "UNVERIFIED")
        self.assertEqual(self.check("local_ref", "/etc/passwd"), "UNVERIFIED")
        (self.root / "link").symlink_to(self.root.parent, target_is_directory=True)
        self.assertEqual(self.check("local_ref", "link"), "UNVERIFIED")

    def test_non_regular_file(self):
        (self.root / "directory").mkdir()
        self.assertEqual(self.check("required_fields", "directory", fields=["id"]), "UNVERIFIED")

    def test_plan_errors(self):
        for plan in ([], {}, [None], [{"id": "C", "kind": "wrong"}], [{"id": "C", "kind": "required_fields"}]):
            with self.subTest(plan=plan), self.assertRaises(ValueError):
                validate(self.root, plan)
        row = {"id": "C", "kind": "local_ref", "path": "a"}
        with self.assertRaises(ValueError):
            validate(self.root, [row, row])


if __name__ == "__main__":
    unittest.main()
