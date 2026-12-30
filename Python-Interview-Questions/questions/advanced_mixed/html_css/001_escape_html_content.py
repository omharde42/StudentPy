"""Question: A Python program places a user name inside an HTML page. How can it prevent the name from being treated as HTML code?

Solution: The example below shows one safe, practical approach.

Explanation: Escape the value with `html.escape` before inserting it into HTML text. This changes characters such as `<` and `>` into harmless entities. Escaping is context-specific: HTML text, HTML attributes, URLs, and JavaScript need different handling.

Why useful: Server-rendered pages often display user input. Correct escaping prevents content from changing the page structure or running as markup.
"""

from html import escape

def render_greeting(user_name):
    safe_name = escape(user_name)
    return f"<p>Hello, {safe_name}!</p>"

print(render_greeting("<Ari & Co>"))
