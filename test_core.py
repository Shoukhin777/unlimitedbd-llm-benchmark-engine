# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import patch,MagicMock
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_median(self):
        self.assertEqual(run(E)["median_generation_tokens_per_second"],11)
    def test_prompt(self):
        self.assertEqual(run(E)["median_prompt_tokens_per_second"],10)
    def test_duration(self):
        d=copy.deepcopy(E);d["fixture"][0]["eval_duration"]=0;self.assertRaises(ValueError,run,d)
    def test_repeat(self):
        self.assertRaises(ValueError,run,dict(E,repeats=3))
    def test_incomplete(self):
        d=copy.deepcopy(E);d["fixture"][0]["done"]=False;self.assertRaises(ValueError,run,d)
    def test_actual_adapter(self):
        from core import live
        with patch("core.request",side_effect=E["fixture"]) as q:self.assertEqual(live(E,"https://example.test")["source"],"authorized_inference");self.assertEqual(q.call_count,2);self.assertFalse(q.call_args.args[2]["stream"])
