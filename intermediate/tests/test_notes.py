import unittest
from intermediate.models.note import Note

class TestNote(unittest.TestCase):

    def test_create(self):
        note = Note("Test", "Code")
        self.assertEqual(note.title, "Test")

if __name__ == "__test_notes__":
    unittest.main()