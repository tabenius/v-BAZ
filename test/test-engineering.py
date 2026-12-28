#!/usr/bin/env python3
"""Static package/security checks for the portable v-BAZ engineering workbench."""
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "engineering" / "index.html"

class EngineeringWorkbenchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = HTML.read_text(encoding="utf-8")

    def test_self_contained_offline(self):
        self.assertIn("connect-src 'none'", self.doc)
        self.assertIn("default-src 'none'", self.doc)
        self.assertIn("form-action 'none'", self.doc)
        self.assertNotIn("<script src=", self.doc)
        self.assertNotIn("https://", self.doc)
        # The required SVG namespace is an http:// URI, not a network request.\n        self.assertNotIn("fetch(", self.doc)\n        self.assertNotIn("XMLHttpRequest", self.doc)\n        self.assertNotIn("WebSocket(", self.doc)

    def test_three_examples_and_editor(self):
        for phrase in ("DAQ · 8 channels", "CAD ↔ Forge", "CNC plasma",
                       "Import local JSON", "Export JSON", "Validate and preview"):
            self.assertIn(phrase, self.doc)
        self.assertIn("ragbaz.vbaz.engineering-example/1", self.doc)
        self.assertIn("status!==\"proposal\"", self.doc)
        self.assertIn("replaceChildren()", self.doc)

    def test_javascript_syntax(self):
        blocks = re.findall(r"<script>(.*?)</script>", self.doc, re.DOTALL)
        self.assertEqual(len(blocks), 1)
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "editor.js"
            src.write_text(blocks[0], encoding="utf-8")
            check = subprocess.run(["node", "--check", str(src)], capture_output=True, text=True)
            self.assertEqual(check.returncode, 0, check.stderr)

    def test_installer_and_firstboot_wired(self):
        windows = (ROOT / "windows/lib/Boot.ps1").read_text(encoding="utf-8")
        provision = (ROOT / "alpine/provision/vbaz-provision.sh").read_text(encoding="utf-8")
        offline = (ROOT / "tools/build-offline-bundle.sh").read_text(encoding="utf-8")
        for text in (windows, provision, offline):
            self.assertIn("engineering/index.html", text.replace("\\", "/"))
        self.assertIn("/opt/vbaz/engineering/index.html", provision)

if __name__ == "__main__":
    unittest.main()
