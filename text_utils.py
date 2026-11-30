from bs4 import BeautifulSoup


def html_to_text(html: str) -> str:
    """Convert the HTML itinerary to readable plain text."""
    soup = BeautifulSoup(html, "html.parser")

    lines = []
    for element in soup.find_all(
        ["h1", "h2", "h3", "h4", "h5", "h6", "p", "li"]
    ):
        text = element.get_text(" ", strip=True)
        if not text:
            continue

        if element.name == "li":
            lines.append(f"- {text}")
        elif element.name.startswith("h"):
            lines.append("")          # blank line before headings
            lines.append(text)
        else:
            lines.append(text)

    # Fallback: if the HTML has none of those tags, return all the text
    if not lines:
        return soup.get_text("\n", strip=True)

    return "\n".join(lines).strip()