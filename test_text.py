from text_utils import html_to_text


def test_html_to_text():
    html = "<h2>Day 1</h2><ul><li>Pyramids</li><li>Khan el-Khalili</li></ul>"
    text = html_to_text(html)
    assert "<" not in text
    assert "Day 1" in text
    assert "- Pyramids" in text
    print(text)