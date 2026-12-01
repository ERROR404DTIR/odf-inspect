import tempfile,unittest,zipfile
from pathlib import Path
from main import inspect
class Tests(unittest.TestCase):
 def test_package(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"x.odt"
   with zipfile.ZipFile(p,"w") as z:
    z.writestr("mimetype","application/vnd.oasis.opendocument.text");z.writestr("meta.xml","<meta><title>Test</title></meta>");z.writestr("content.xml",'<doc><a href="https://example.test"/></doc>')
   r=inspect(p)
  self.assertEqual(r["files"],3);self.assertEqual(r["metadata"]["title"],"Test");self.assertEqual(len(r["external_links"]),1)
 def test_bad_zip(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"bad.odt";p.write_text("no zip")
   with self.assertRaises(zipfile.BadZipFile):inspect(p)
