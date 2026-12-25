import unittest,random
from behaviour import next_activity,mood_after,due_reminders,diary_entry
class T(unittest.TestCase):
 def test_nap(self): self.assertEqual(next_activity(90,10),"nap")
 def test_mood(self): self.assertEqual(mood_after(95,"play"),100)
 def test_reminder(self): self.assertEqual(len(due_reminders([{"time":"10:00"}], "10:00")),1)
 def test_diary(self): self.assertIn("line",diary_entry("dance",90))
if __name__=="__main__": unittest.main()
