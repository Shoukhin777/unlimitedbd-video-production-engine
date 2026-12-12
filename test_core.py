# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import patch
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_duration(self):
        self.assertEqual(run(E)["duration_seconds"],0.5)
    def test_odd(self):
        self.assertRaises(ValueError,run,dict(E,width=321))
    def test_frame_limit(self):
        self.assertRaises(ValueError,run,dict(E,frames=601))
    def test_fps(self):
        self.assertRaises(ValueError,run,dict(E,fps=0))
    def test_missing(self):
        from core import assemble
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);f=p/"ffmpeg";f.touch();self.assertRaises(ValueError,assemble,E,f,p,p/"output.mp4")
    def test_mock_encode(self):
        from core import assemble
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);f=p/"ffmpeg";f.touch();(p/"frame-000001.png").write_bytes(b"sample")
            def emit(args,**kw):Path(args[-1]).write_bytes(b"x"*100)
            with patch("core.subprocess.run",side_effect=emit):self.assertTrue(assemble(dict(E,frames=1),f,p,p/"out.mp4")["created"])
