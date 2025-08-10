
import unittest
from story_generator import StoryGenerator

class TestStoryGenerator(unittest.TestCase):
    def test_mock_output_nonempty(self):
        g = StoryGenerator(backend="mock")
        out = g.generate_story("I open the heavy door", tone="neutral")
        self.assertIsInstance(out, str)
        self.assertTrue(len(out.strip()) > 0)

if __name__ == "__main__":
    unittest.main()
