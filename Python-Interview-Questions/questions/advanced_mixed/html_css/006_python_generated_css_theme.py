"""Question: How can Python choose a CSS color theme without inserting arbitrary CSS from a user?

Solution: The example below shows one safe, practical approach.

Explanation: Define named themes in Python and select only a matching entry. Put the chosen, trusted color values into CSS custom properties. Reject unknown names or choose a default theme.

Why useful: This demonstrates a safe way to connect Python settings with CSS while keeping presentation values controlled.
"""

THEMES = {
    "light": {"background": "#ffffff", "foreground": "#202124"},
    "dark": {"background": "#202124", "foreground": "#ffffff"},
}

def theme_css(theme_name):
    theme = THEMES.get(theme_name)
    if theme is None:
        raise ValueError("unknown theme")
    return (
        ":root { "
        f"--page-bg: {theme['background']}; "
        f"--page-text: {theme['foreground']}; "
        "}"
    )

print(theme_css("dark"))
