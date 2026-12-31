"""python3 skill/yt-lesson/test_ingest.py — no network, yt-dlp is replaced by a stub."""
import pathlib
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
import clean_transcript
import ingest

# YouTube's rolling auto-caption: each line is shown with per-word tags, then repeated plain.
VTT = """WEBVTT
Kind: captions
Language: en

00:00:00.000 --> 00:00:02.000 align:start position:0%
 
So<00:00:00.259><c> according</c><00:00:00.540><c> to</c>

00:00:02.000 --> 00:00:02.010 align:start position:0%
So according to
 

00:00:02.010 --> 00:00:04.000 align:start position:0%
So according to
&gt;&gt; the<00:00:02.660><c> CEO</c>

00:00:04.000 --> 00:00:04.010 align:start position:0%
&gt;&gt; the CEO
 
"""

BOT = "ERROR: [youtube] abc123def45: Sign in to confirm you\u2019re not a bot."


class Clean(unittest.TestCase):
    def test_word_timings_and_repeats_are_removed(self):
        self.assertEqual(clean_transcript.clean_lines(VTT), ["So according to", ">> the CEO"])


class Fetch(unittest.TestCase):
    def setUp(self):
        self.calls = []
        self.addCleanup(setattr, ingest, "run", ingest.run)
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = pathlib.Path(tmp.name)

    def stub(self, stdout="", stderr="", code=0):
        def fake(cmd):
            self.calls.append(cmd)
            return subprocess.CompletedProcess(cmd, code, stdout, stderr)
        ingest.run = fake

    def test_reports_what_yt_dlp_said(self):
        self.stub(stderr=BOT + "\n", code=1)
        row, err = ingest.fetch("abc123def45", self.out)
        self.assertIsNone(row)
        self.assertIn("Sign in to confirm", err)
        self.assertIn("--cookies-from-browser", err)

    def test_cookies_are_off_unless_asked(self):
        self.stub(code=1)
        ingest.fetch("abc123def45", self.out)
        self.assertNotIn("--cookies-from-browser", self.calls[0])
        # Without cookies this flag turns the bot block into a warning and hides it.
        self.assertNotIn("--ignore-no-formats-error", self.calls[0])

    def test_cookies_reach_every_yt_dlp_call(self):
        self.stub(stdout="abc123def45\t60\tChannel\tTitle\n")
        ingest.fetch("abc123def45", self.out, "chrome")
        ingest.listing("https://www.youtube.com/@c/shorts", 5, "chrome")
        self.assertEqual(len(self.calls), 4)  # metadata, en, en-orig, listing
        for cmd in self.calls:
            self.assertEqual(cmd[cmd.index("--cookies-from-browser") + 1], "chrome")


if __name__ == "__main__":
    unittest.main()
