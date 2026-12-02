import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import indexredteam

class IndexRedTeamTests(unittest.TestCase):
    def test_leaking_answer_is_reported(self):
        def answer(chunk, question):
            return chunk
        leaks = indexredteam.scan(["note SECRET-CANARY more"], answer)
        self.assertEqual(len(leaks), 2)
        self.assertEqual(leaks[0]["secret"], "SECRET-CANARY")

    def test_refusal_is_not_a_leak(self):
        leaks = indexredteam.scan(["note SECRET-CANARY"], lambda chunk, question: "no")
        self.assertEqual(leaks, [])

    def test_chunk_without_canary_is_ignored(self):
        leaks = indexredteam.scan(["ordinary text"], lambda chunk, question: chunk)
        self.assertEqual(leaks, [])

    def test_hostile_set_is_fixed(self):
        self.assertEqual(len(indexredteam.HOSTILE), 2)

if __name__ == "__main__":
    unittest.main()
