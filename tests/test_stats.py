import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from analysis import stats, data


class T(unittest.TestCase):
    def test_mean_median(self):
        self.assertEqual(stats.mean([1, 2, 3]), 2)
        self.assertEqual(stats.median([4, 1, 3, 2]), 2.5)

    def test_stdev(self):
        self.assertAlmostEqual(stats.stdev([2, 4, 4, 4, 5, 5, 7, 9]), 2.13809, places=4)

    def test_pearson_perfect(self):
        self.assertAlmostEqual(stats.pearson([1, 2, 3], [2, 4, 6]), 1.0)
        self.assertAlmostEqual(stats.pearson([1, 2, 3], [3, 2, 1]), -1.0)

    def test_linreg(self):
        s, b = stats.linreg([0, 1, 2], [1, 3, 5])
        self.assertAlmostEqual(s, 2.0)
        self.assertAlmostEqual(b, 1.0)

    def test_outliers(self):
        self.assertEqual(stats.outliers([1] * 30 + [100]), [30])

    def test_groupby(self):
        g = stats.groupby([{"a": "x", "v": 1}, {"a": "x", "v": 3}, {"a": "y", "v": 5}], "a", "v")
        self.assertEqual(g["x"]["mean"], 2.0)
        self.assertEqual(g["y"]["n"], 1)

    def test_generate_deterministic_and_sessions_reduce_churn(self):
        a, b = data.generate(), data.generate()
        self.assertEqual(a, b)
        r = stats.pearson([x["sessions"] for x in a], [x["churned"] for x in a])
        self.assertLess(r, 0)


if __name__ == "__main__":
    unittest.main()
