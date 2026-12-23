import base64
import json
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1]
ROOT = SOURCE.parent
DATA = SOURCE / "data"
MEDIA = SOURCE / "media"

COMPANY = json.loads((DATA / "company.json").read_text())
LIVE = json.loads((DATA / "live.json").read_text())
FONT = base64.b64encode((MEDIA / "font.woff2").read_bytes()).decode()
MOTION = (MEDIA / "motion.css").read_text().strip()

GREEN, AMBER, CORAL, VIOLET = "#2fbf8f", "#ffb547", "#ff6b5e", "#8b5cf6"
THEMES = {
    "light": dict(
        ink="#12293a",
        muted="#4f6676",
        title="#0f4a70",
        blue="#2087ca",
        deep="#114e78",
        sky="#8fd3f8",
        panel="#eaf5fc",
        panel2="#d5ebf9",
        card="#f3f9fd",
        line="#c9deeb",
        top="#ffffff",
        left="#b9dbef",
        right="#9cc9e4",
    ),
    "dark": dict(
        ink="#e6eff6",
        muted="#9db2c1",
        title="#a5dafa",
        blue="#2f9be2",
        deep="#1b6ba3",
        sky="#6fc3f3",
        panel="#0b2236",
        panel2="#0f3350",
        card="#10202e",
        line="#27435a",
        top="#1d4a6b",
        left="#12344e",
        right="#0c273c",
    ),
}
