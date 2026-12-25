import os, tempfile, unittest
os.environ["BHOOTU_DB"] = tempfile.mktemp(suffix=".db")
import server
class TestBhootu(unittest.TestCase):
    def test_tasks(self):
        server.add_task("Drink water"); self.assertEqual(len(server.list_tasks()), 1)
    def test_mood(self):
        server.log_mood("dancing", 95); self.assertEqual(server.latest_mood()["mood"], "dancing")
if __name__ == "__main__": unittest.main()
