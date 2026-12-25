import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PackageTest(unittest.TestCase):
    def test_marketplace_plugin(self):
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        (entry,) = market["plugins"]
        self.assertEqual(f"{entry['name']}@{market['name']}", "infron@infron")
        root = ROOT / entry["source"]
        plugin = json.loads((root / ".claude-plugin/plugin.json").read_text())
        self.assertEqual(plugin["name"], entry["name"])
        self.assertTrue(plugin["version"])
        self.assertEqual(root / "skills", ROOT / "plugins/infron/skills")
