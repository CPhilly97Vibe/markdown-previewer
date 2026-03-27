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
        self.assertEqual(render_markdown("**bold**"), "<p><strong>bold</strong></p>")

    def test_italic(self):
        self.assertEqual(render_markdown("*italic*"), "<p><em>italic</em></p>")

    def test_paragraph(self):
        self.assertEqual(render_markdown("plain text"), "<p>plain text</p>")

    def test_paragraph_merges_consecutive_lines(self):
        self.assertEqual(
            render_markdown("first line\nsecond line"),
            "<p>first line second line</p>",
        )

    def test_inline_formatting_inside_blocks(self):
        self.assertEqual(
            render_markdown("# **Title**\n\n- *one*\n- **two**\n\nA *short* paragraph."),
            "<h1><strong>Title</strong></h1>\n<ul>\n<li><em>one</em></li>\n<li><strong>two</strong></li>\n</ul>\n<p>A <em>short</em> paragraph.</p>",
        )

    def test_html_is_escaped(self):
        self.assertEqual(
            render_markdown("<script>alert('x')</script> and **bold**"),
            "<p>&lt;script&gt;alert(&#x27;x&#x27;)&lt;/script&gt; and <strong>bold</strong></p>",
        )

    def test_unmatched_markers_remain_literal(self):
        self.assertEqual(
            render_markdown("This has **unfinished bold"),
            "<p>This has **unfinished bold</p>",
        )

if __name__ == "__main__":
    unittest.main()
