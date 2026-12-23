import math

from drawing.config import COMPANY, MEDIA

LOGOS = sorted((MEDIA / "clients").glob("*.webp"))
TOTAL = sum(COMPANY["sectors"].values())
FOUNDED = min(COMPANY["timeline"])
WIDE, NARROW, GAP = 846, 380, 18
PITCH = (WIDE + GAP) / 4
COLUMN = PITCH - GAP
MONTHS = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
]


def columns_of(count, columns):
    return math.ceil(count / columns)
