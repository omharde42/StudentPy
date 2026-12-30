"""Question: A Python page shows an order status using CSS classes. How can it avoid putting arbitrary user text into a class name?

Solution: The example below shows one safe, practical approach.

Explanation: Map known status values to a fixed set of CSS class names. For an unknown status, use a safe default. The HTML class is selected from program-controlled values, not copied from the request.

Why useful: Allowlisting keeps the page styling predictable and prevents data values from becoming markup instructions.
"""

from html import escape

STATUS_CLASSES = {
    "pending": "badge-pending",
    "shipped": "badge-shipped",
    "cancelled": "badge-cancelled",
}

def render_status(status):
    css_class = STATUS_CLASSES.get(status, "badge-unknown")
    label = escape(status.title())
    return f'<span class="badge {css_class}">{label}</span>'

print(render_status("shipped"))
