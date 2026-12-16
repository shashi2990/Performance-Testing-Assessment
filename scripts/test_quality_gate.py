import tempfile
import unittest
from pathlib import Path
from scripts.quality_gate import summarize, main

class QualityGateTests(unittest.TestCase):
    def test_gate_pass_and_fail(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.jtl"
            path.write_text("elapsed,success\n100,true\n200,false\n")
            self.assertEqual(summarize(path), {"samples": 2, "p95_ms": 200, "error_pct": 50})
            args = [str(path), "--max-p95-ms", "200", "--max-error-pct", "50"]
            self.assertEqual(main(args), 0)
            self.assertEqual(main(args + ["--min-samples", "3"]), 1)
            self.assertEqual(main(args + ["--max-p95-ms", "199"]), 1)
            self.assertEqual(main(args + ["--max-error-pct", "49"]), 1)
    def test_empty_and_malformed_fail_closed(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.jtl"
            for text in ("elapsed,success\n", "elapsed,success\nNaN,true\n", "elapsed,success\n20,x\n"):
                path.write_text(text)
                with self.assertRaises(ValueError):
                    summarize(path)
