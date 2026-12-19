"""Render a self-contained dashboard after a successful API read."""
from pathlib import Path
from xml.sax.saxutils import escape

from metrics import collect

TARGET = Path(__file__).resolve().parents[1] / "assets/engineering-dashboard.svg"


def render(data):
    cards = []
    for i, (key, label) in enumerate([
        ("repositories", "Repositories"), ("languages", "Languages"),
        ("stars", "Stars"), ("forks", "Forks")
    ]):
        color = "#54ebcc" if i % 2 else "#63dcff"
        cards.append(f'''    <g transform="translate({24 + 220*i} 72)">
      <rect width="205" height="120" rx="14" fill="#10263f" stroke="#264963"/>
      <path d="M18 0h44" stroke="{color}" stroke-width="4"/>
      <text x="18" y="58" font-size="46" font-weight="bold">{int(data[key]):,}</text>
      <text x="18" y="96" font-size="22" fill="{color}">{label}</text>
    </g>''')
    content = "\n".join(cards)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 913 216" role="img" aria-labelledby="title">
  <title id="title">Public GitHub repositories excluding forks</title>
  <rect width="913" height="216" rx="20" fill="#071529"/>
  <g font-family="Arial,sans-serif" fill="#f0faff">
    <text x="26" y="44" font-size="24" font-weight="bold">Public repositories</text>
    <text x="884" y="44" text-anchor="end" font-size="20" fill="#b0cadf">{escape(data["date"])} UTC</text>
{content}
  </g>
</svg>
'''


if __name__ == "__main__":
    snapshot = collect()
    TARGET.write_text(render(snapshot), encoding="utf-8", newline="\n")
    print(snapshot)
