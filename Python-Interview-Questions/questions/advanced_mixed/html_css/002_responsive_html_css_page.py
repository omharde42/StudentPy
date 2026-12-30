"""Question: How can Python return a small page whose CSS adapts from a phone screen to a wide screen?

Solution: The example below shows one safe, practical approach.

Explanation: Python can assemble the page while CSS controls presentation. A media query changes the layout at a chosen viewport width. Keep styling in CSS rules rather than adding layout decisions to Python logic.

Why useful: This separates responsibilities: Python supplies content, HTML describes structure, and CSS describes appearance.
"""

from html import escape


def render_catalog(items):
    cards = "".join(
        f'<li class="card">{escape(item)}</li>' for item in items
    )
    style = """
    <style>
      .catalog { display: grid; grid-template-columns: 1fr; gap: 1rem; }
      @media (min-width: 700px) {
        .catalog { grid-template-columns: repeat(3, 1fr); }
      }
    </style>
    """
    return f'{style}<ul class="catalog">{cards}</ul>'

print(render_catalog(["Python", "SQL"]))
