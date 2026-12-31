"""python3 tools/test_build.py — builds a throwaway lesson into a temp folder."""
import contextlib
import io
import pathlib
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import build

LESSON = """LESSON = {"id": "t-closing", "title": "T", "subject": "T", "standfirst": "T",
    "audience": "T", "notes": ["judgeable-work", "week-two-dip"], "bridges": {},
    "closing": {"title": "End", "body": %r}}
"""


class Closing(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = pathlib.Path(tmp.name)
        self.addCleanup(setattr, build, "ROOT", build.ROOT)
        build.ROOT = self.dir

    def build(self, body):
        path = self.dir / "t-closing.py"
        path.write_text(LESSON % body)
        with contextlib.redirect_stdout(io.StringIO()):
            build.build_lesson(path)
        return [(self.dir / f"t-closing{s}.html").read_text() for s in ("", "-deck")]

    def test_note_links_render_as_concept_names(self):
        page, deck = self.build("See [[week-two-dip]] and [[skill-from-corrections]].")
        # In this lesson: an anchor. Taught elsewhere: a link to that lesson. Deck: the name only.
        self.assertIn('<a class="ref" href="#week-two-dip">The week-two quit</a>', page)
        self.assertIn('.html#skill-from-corrections">A skill is the corrections, not the process</a>', page)
        self.assertIn("<em>The week-two quit</em>", deck)
        self.assertNotIn("[[week-two-dip]]", page + deck)

    def test_unknown_link_stops_the_build(self):
        with self.assertRaisesRegex(SystemExit, "no-such-note"):
            self.build("See [[no-such-note]].")


if __name__ == "__main__":
    unittest.main()
