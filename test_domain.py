import unittest
from pathlib import Path


class DomainDocsTests(unittest.TestCase):
    def test_relationships_have_documented_entities(self):
        doc = (Path(__file__).resolve().parents[1] / "docs/domain.md").read_text(encoding="utf-8")
        diagram = doc.split("erDiagram", 1)[1].split("```", 1)[0]
        for edge in diagram.strip().splitlines():
            parent, _, child = edge.split()[:3]
            for entity in (parent, child):
                self.assertIn(f"({entity})", doc)
