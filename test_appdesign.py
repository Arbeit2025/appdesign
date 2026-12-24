import unittest
from appdesign_core import *

class TestDesign(unittest.TestCase):
    def test_all_categories(self):
        for cat in CATEGORIES:
            b=Brief.parse({"name":"Test","category":cat})
            result=shortlist(b)
            self.assertEqual(len({s["id"] for s in result["styles"]}),3)
            self.assertTrue(result["comparison_url"].startswith(GALLERY+"?pick="))
            for s in result["styles"]:
                doc=design_spec(b,s["id"])
                self.assertIn(s["accent"],doc)
                self.assertIn("既存の機能",doc)
                self.assertTrue(all(item["pass"] for item in s["review"]),s["id"])
                self.assertIn(doc,ai_prompt(b,s["id"]))
    def test_invalid(self):
        for data in ({},{"name":"x","category":"bad"},{"name":"x","purpose":"x"*2001},{"name":"x","platform":[]},{"name":"x\ny"}):
            with self.assertRaises(ValueError): Brief.parse(data)
        with self.assertRaises(ValueError): design_spec(Brief("x"),"invalid")
    def test_contrast(self):
        self.assertEqual(contrast("#FFFFFF","#000000"),21)
        self.assertEqual(contrast("#123456","#123456"),1)
        with self.assertRaises(ValueError): contrast("red","#000000")
    def test_brief(self):
        b=Brief.parse({"name":"StoryPlanner","category":"創作・読書","platform":"iOS / SwiftUI","purpose":"創作","requirements":"既存機能保持"})
        d=design_spec(b,"violet")
        self.assertIn("既存機能保持",d)
        self.assertIn("44pt",d)
        self.assertIn("創作",d)

if __name__=="__main__": unittest.main()
