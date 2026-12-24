"""Offline checks. Never execute notebook setup or launch the UI."""
import ast
import json
from pathlib import Path
import re
import tempfile
import threading
import unittest

NOTEBOOK = Path(__file__).resolve().parents[1] / "Voice_Lab_Dual_T4.ipynb"
CELLS = json.loads(NOTEBOOK.read_text(encoding="utf-8"))["cells"]
CODE = ["".join(c["source"]) for c in CELLS if c["cell_type"] == "code"]


def function(name, **scope):
    node, = [n for source in CODE for n in ast.parse(source).body
             if isinstance(n, ast.FunctionDef) and n.name == name]
    exec(compile(ast.Module(body=[node], type_ignores=[]), name, "exec"), scope)
    return scope[name]


class NotebookTests(unittest.TestCase):
    def test_clean_cells(self):
        self.assertEqual(len(CODE), 5)
        for cell in CELLS:
            self.assertFalse(cell.get("outputs"))
            self.assertIsNone(cell.get("execution_count"))
            self.assertFalse(cell.get("attachments"))

    def test_syntax(self):
        for source in CODE:
            compile(source, "cell", "exec")
        worker, = [n.value.value for source in CODE for n in ast.parse(source).body
                   if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)
                   and n.targets[0].id == "worker_source"]
        compile(worker, "worker", "exec")

    def test_sections(self):
        split = function("split_script", re=re)
        self.assertEqual(split(" first\n\n दूसरा "), ["first", "दूसरा"])
        self.assertEqual(split("hello world", 6), ["hello", "world"])
        self.assertEqual(split("abcdefg", 3), ["abc", "def", "g"])
        self.assertEqual(split("   "), [])
        with self.assertRaises(ValueError):
            split("x", 0)

    def test_clear_preserves_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            files = [root / name for name in ("project.json", "voice.wav", "backup.zip")]
            output = root / "outputs" / "result.wav"
            output.parent.mkdir()
            for path in files + [output]:
                path.touch()
            clear = function("clear", ROOT=root, REF=files[1], PROJECT=files[0],
                             lock=threading.RLock(), release_all=lambda: None,
                             display=lambda x: [], defaults=lambda: [])
            clear()
            clear()
            self.assertFalse(any(p.exists() for p in files))
            self.assertTrue(output.exists())
