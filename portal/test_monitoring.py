import io
import json
import unittest
from monitoring import snapshot, QUERIES

class MonitoringTests(unittest.TestCase):
    def test_valid(self):
        def opener(url, timeout):
            self.assertEqual(timeout, 2)
            return io.BytesIO(json.dumps({"status":"success","data":{"resultType":"vector","result":[{"value":[0,"1"]}]}}).encode())
        self.assertEqual(snapshot(opener=opener), dict.fromkeys(QUERIES, 1.0))

    def test_unavailable(self):
        def opener(url, timeout):
            raise TimeoutError()
        self.assertEqual(snapshot(opener=opener), dict.fromkeys(QUERIES))

    def test_invalid_values(self):
        for value in ("NaN", "+Inf", "-1", "bad"):
            def opener(url, timeout):
                return io.BytesIO(json.dumps({"status":"success","data":{"resultType":"vector","result":[{"value":[0,value]}]}}).encode())
            self.assertEqual(snapshot(opener=opener), dict.fromkeys(QUERIES))
