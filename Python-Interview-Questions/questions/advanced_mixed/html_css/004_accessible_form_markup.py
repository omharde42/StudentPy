"""Question: How can Python generate an HTML form that connects a visible label to its input?

Solution: The example below shows one safe, practical approach.

Explanation: Give the input a stable id and set the label’s `for` attribute to the same value. Use a real button and include validation guidance as readable text. Escape dynamic values before placing them in markup.

Why useful: Accessible labels help screen-reader users and make form controls easier to use on mobile devices.
"""

from html import escape

def render_name_form(value=""):
    safe_value = escape(value, quote=True)
    return (
        '<form method="post">'
        '<label for="display-name">Display name</label>'
        f'<input id="display-name" name="name" value="{safe_value}" required>'
        '<p id="name-help">Use up to 80 characters.</p>'
        '<button type="submit">Save</button>'
        '</form>'
    )

print(render_name_form("Ari"))
