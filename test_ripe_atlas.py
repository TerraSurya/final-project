"""Offline checks for the functions used by the Colab notebook."""

import json
from pathlib import Path
import tempfile
import unittest

NOTEBOOK = Path(__file__).with_name("analisis_ripe_atlas.ipynb")


def load_cell(tag, namespace):
    notebook = json.loads(NOTEBOOK.read_text())
    cell = next(cell for cell in notebook["cells"] if tag in cell["metadata"].get("tags", []))
    exec(compile("".join(cell["source"]), NOTEBOOK.name, "exec"), namespace)


class AcquisitionTest(unittest.TestCase):
    def test_empty_batch_is_recorded_and_boundary_is_half_open(self):
        from datetime import UTC, datetime, timedelta

        ns = {}
        load_cell("acquisition", ns)
        start = datetime(2026, 12, 9, tzinfo=UTC)
        stop = start + timedelta(days=1)
        tick = int(start.timestamp())

        def fake_request(url, params):
            self.assertEqual(params["probe_ids"], "6521")
            if "/2001/" in url:
                return []
            return [{"timestamp": tick}, {"timestamp": int(stop.timestamp())}]

        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            manifest = ns["fetch_pings"]([6521], start, stop, base, fetch=fake_request)
            self.assertEqual([item["rows"] for item in manifest], [1, 0])
            self.assertEqual([item["status"] for item in manifest], ["ok", "empty"])
            rows = [json.loads(line) for line in (base / "pings.jsonl").read_text().splitlines()]
            self.assertEqual(rows, [{"timestamp": tick, "_requested_msm": 1001}])

    def test_failed_batch_preserves_progress_and_resumes(self):
        from datetime import UTC, datetime, timedelta
        from http.client import IncompleteRead

        ns = {}
        load_cell("acquisition", ns)
        start = datetime(2026, 12, 9, tzinfo=UTC)
        calls = []

        def failing(url, params):
            calls.append(url)
            if "/2001/" in url:
                raise IncompleteRead(b"partial response")
            return []

        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            with self.assertRaisesRegex(RuntimeError, "2001"):
                ns["fetch_pings"]([1], start, start + timedelta(days=1), base, fetch=failing)
            self.assertEqual(len(calls), 2)
            calls.clear()
            ns["fetch_pings"]([1], start, start + timedelta(days=1), base,
                              fetch=lambda url, params: calls.append(url) or [])
            self.assertEqual(len(calls), 1)
            self.assertIn("/2001/", calls[0])


class SparkMetricsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from pyspark.sql import SparkSession

        cls.spark = (SparkSession.builder.master("local[2]").appName("ripe-test")
                     .config("spark.sql.session.timeZone", "UTC")
                     .config("spark.sql.shuffle.partitions", "2")
                     .getOrCreate())
        cls.spark.sparkContext.setLogLevel("ERROR")

    @classmethod
    def tearDownClass(cls):
        cls.spark.stop()

    def test_pairing_keeps_timeout_and_excludes_unmatched_hours(self):
        ns = {}
        load_cell("spark-metrics", ns)
        schema = """prb_id LONG, msm_id INT, af INT, timestamp LONG, sent INT, rcvd INT,
                    result ARRAY<STRUCT<rtt: DOUBLE, dup: INT>>, _requested_msm INT"""
        rows = [
            (1, 1001, 4, 10, 3, 0, [], 1001),
            (1, 1001, 4, 10, 3, 0, [], 1001),
            (1, 1001, 4, 20, 3, 1, [(10.0, None), (999.0, 1)], 1001),
            (1, 2001, 6, 25, 3, 3, [(20.0, None), (21.0, None), (22.0, None)], 2001),
            (1, 1001, 4, 3610, 3, 3, [(30.0, None)], 1001),
            (1, 2001, 6, 40, 2, 3, [], 2001),
            (1, 2001, 6, 7200, 3, 3, [], 2001),
            (2, 1001, 4, 11, 3, 3, [(1.0, None)], 1001),
            (2, 2001, 6, 12, 3, 3, [], 2001),
        ]
        clean = ns["clean_pings"](self.spark.createDataFrame(rows, schema), 0, 7200)
        self.assertEqual(clean.count(), 6)
        data = ns["paired_metrics"](clean)
        loss = {(row.prb_id, row.af): row for row in data["hourly"].collect()}
        self.assertAlmostEqual(loss[1, 4].loss_pct, 100 * 5 / 6)
        self.assertEqual(loss[1, 6].loss_pct, 0)
        self.assertEqual(loss[2, 6].rtt_count, 0)
        self.assertEqual({row.prb_id for row in data["rtt_summary"].collect()}, {1})


if __name__ == "__main__":
    unittest.main()
