import tempfile
import unittest
from pathlib import Path
from analyze import load_csv, summarize, FIELDS


class AnalysisTest(unittest.TestCase):
    def test_synthetic(self):
        path = Path(__file__).parent / "samples" / "synthetic.csv"
        result = summarize(load_csv(path))
        self.assertEqual(result["samples"], 4)
        self.assertAlmostEqual(result["position_rmse_m"], (0.06 / 4)**0.5)
        self.assertAlmostEqual(result["max_error_m"], 0.2)
        self.assertAlmostEqual(result["estimated_distance_m"], 3.1)

    def test_invalid_csv(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.csv"
            for text in [
                "time_s,ref_x\n0,0\n",
                ",".join(FIELDS) + "\n0,0,0,0,NaN,0,0\n",
                ",".join(FIELDS) + "\n1,0,0,0,0,0,0\n1,0,0,0,0,0,0\n",
            ]:
                path.write_text(text, encoding="utf-8")
                with self.assertRaises(ValueError):
                    load_csv(path)

    def test_empty(self):
        with self.assertRaises(ValueError):
            summarize([])


if __name__ == "__main__":
    unittest.main()
