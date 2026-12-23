from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from check_links import check_local


class GuideLinks(TestCase):
    def test_pages_links_use_the_reader_in_this_checkout(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "index.html").write_text('<h2 id="f-6-editor">Editor</h2>')
            (root / "README.md").write_text(
                "[Editor](https://fredgis.github.io/BookWorkload/#f-6-editor)\n\n"
                "[Old](https://fredgis.github.io/BookWorkload/#f-old)\n\n"
                "[Guide](guide.md)\n"
            )
            (root / "work").mkdir()
            errors, _ = check_local(root / "work" / "..")
            self.assertEqual(len(errors), 2, errors)
            self.assertIn("#f-old", " ".join(errors))
            self.assertIn("guide.md", " ".join(errors))
