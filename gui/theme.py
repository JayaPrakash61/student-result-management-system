
# gui/theme.py

import customtkinter as ctk

# Warm neutral colour palette
COLORS = {
    "background": "#F3F0EA",
    "sidebar": "#E9E4DB",
    "surface": "#FBF9F5",
    "surface_alt": "#F1EDE6",
    "glass": "#FFFFFF",
    "border": "#E4DED4",

    "primary": "#8C7966",
    "primary_hover": "#75634F",

    "text": "#292722",
    "text_secondary": "#81796F",
    "text_muted": "#A49C91",

    "success": "#718B73",
    "danger": "#B8756C",
    "warning": "#C39A60",

    "shadow": "#D9D2C8",
}

# Typography
FONTS = {
    "heading": ("Segoe UI", 26, "bold"),
    "subheading": ("Segoe UI", 18, "bold"),
    "body": ("Segoe UI", 13),
    "small": ("Segoe UI", 11),
    "button": ("Segoe UI", 13, "bold"),
    "stat": ("Segoe UI", 28, "bold"),
}

# Rounded corner settings
RADIUS = {
    "large": 22,
    "medium": 16,
    "small": 11,
}

# Apply the theme
def apply_theme():
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("green")
