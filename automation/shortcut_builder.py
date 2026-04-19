import plistlib
from pathlib import Path
from typing import Any

# Apple's preset Shortcut icon background colors (32-bit ARGB integers)
ICON_COLORS = {
    "red":    4282601983,
    "orange": 4251333119,
    "yellow": 4274264319,
    "green":   431817727,
    "teal":   1440408319,
    "blue":    463140863,
    "purple": 3121731583,
    "pink":   3937053695,
    "gray":   2846468607,
}

# A small set of reliable glyph numbers (SF Symbols internal IDs used by Shortcuts)
ICON_GLYPHS = {
    "sun":       59511,
    "moon":      59714,
    "star":      59448,
    "heart":     59593,
    "list":      59630,
    "bell":      59414,
    "clock":     59500,
    "person":    59431,
    "phone":     59437,
    "gear":      59536,
    "briefcase": 59556,
    "music":     59488,
    "fitness":   59607,
    "home":      59572,
}


class ShortcutBuilder:
    def __init__(self, name: str, icon_color: str = "blue", icon_glyph: str = "star"):
        self.name = name
        self.actions: list[dict[str, Any]] = []
        self.icon_color = ICON_COLORS.get(icon_color, ICON_COLORS["blue"])
        self.icon_glyph = ICON_GLYPHS.get(icon_glyph, ICON_GLYPHS["star"])

    def add_action(self, action: dict) -> "ShortcutBuilder":
        self.actions.append(action)
        return self

    def _plist_data(self) -> dict:
        return {
            "WFWorkflowActions": self.actions,
            "WFWorkflowClientVersion": "1240.0.0.0",
            "WFWorkflowHasShortcutInputVariables": False,
            "WFWorkflowIcon": {
                "WFWorkflowIconGlyphNumber": self.icon_glyph,
                "WFWorkflowIconStartColor": self.icon_color,
            },
            "WFWorkflowImportQuestions": [],
            "WFWorkflowInputContentItemClasses": [],
            "WFWorkflowMinimumClientVersion": 900,
            "WFWorkflowMinimumClientVersionString": "900",
            "WFWorkflowName": self.name,
            "WFWorkflowOutputContentItemClasses": [],
            "WFWorkflowTypes": [],
        }

    def save(self, output_dir: str = "shortcuts") -> Path:
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        safe_name = "".join(c if c.isalnum() or c in " -_" else "_" for c in self.name)
        file_path = Path(output_dir) / f"{safe_name}.shortcut"
        with open(file_path, "wb") as f:
            plistlib.dump(self._plist_data(), f, fmt=plistlib.FMT_BINARY)
        return file_path
