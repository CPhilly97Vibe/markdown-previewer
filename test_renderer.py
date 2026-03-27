import unittest

from renderer import render_markdown

class RenderMarkdownTests(unittest.TestCase):
    def test_h1(self):
        self.assertEqual(render_markdown("# Title"), "<h1>Title</h1>")

    def test_h2(self):
        self.assertEqual(render_markdown("## Subtitle"), "<h2>Subtitle</h2>")

    def test_list(self):
        self.assertEqual(render_markdown("- one\n- two"), "<ul>\n<li>one</li>\n<li>two</li>\n</ul>")

    def test_bold(self):
        self.assertIn("<strong>bold</strong>", render_markdown("**bold**"))

    def test_italic(self):
        self.assertIn("<em>italic</em>", render_markdown("*italic*"))

if __name__ == "__main__":
    unittest.main()
