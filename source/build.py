import hashlib
import shutil
from html import escape
from urllib.parse import quote

from drawing import banners, buttons, charts, sections
from drawing.canvas import render
from drawing.config import COMPANY, LIVE, ROOT, THEMES
from drawing.layout import FOUNDED, LOGOS, TOTAL

ASSETS = ROOT / "assets"
REMOTE = f"https://raw.githubusercontent.com/{COMPANY['github']}/.github/main"
SMALL = ["(max-width: 600px)", "(min-width: 768px) and (max-width: 1011px)"]
DARK = "(prefers-color-scheme: dark)"
SECTIONS = {
    "services": sections.services,
    "clients": sections.clients,
    "projects": sections.projects,
    "process": sections.process,
    "record": charts.record,
    "pulse": charts.pulse,
    "stack": sections.stack,
    "timeline": sections.timeline,
}
FILES = {}


def draw(name, painter, label, resize=True, themed=True):
    for theme_name in THEMES if themed else ["light"]:
        for narrow in (False, True) if resize else (False,):
            FILES[name + ("-m" if narrow else "") + ("-dark" if theme_name == "dark" else "") + ".svg"] = (
                render(*painter(THEMES[theme_name], narrow), label)
            )

    def picture(folder, attributes='width="100%"'):
        choices = []
        if resize and themed:
            choices += [(f"{media} and {DARK}", "-m-dark") for media in SMALL]
        if resize:
            choices += [(media, "-m") for media in SMALL]
        if themed:
            choices.append((DARK, "-dark"))
        sources = "".join(
            f'<source media="{media}" srcset="{folder}/{name}{ending}.svg">' for media, ending in choices
        )
        return (
            f'<picture>{sources}<img src="{folder}/{name}.svg" {attributes} alt="{escape(label)}"></picture>'
        )

    return picture


def describe(name):
    listed = {
        "services": [f"{title}: {note}" for _, title, note in COMPANY["services"]],
        "clients": [
            f"Logos of {len(LOGOS)} clients, including Isuzu, Suzuki, Bio Farma, Paragon, Atlas Copco,"
            " BNI, and Telkomsigma."
        ],
        "projects": [f"{title}: {note}" for _, title, note, _ in COMPANY["projects"]],
        "process": [f"{index}. {title}: {note}" for index, (title, note) in enumerate(COMPANY["process"], 1)],
        "record": (
            [f"{TOTAL} projects."] + [f"{label}: {count}." for label, count in COMPANY["sectors"].items()]
        ),
        "pulse": [
            f"{sum(LIVE['commits'].values()):,} commits in 12 months across {LIVE['repositories']}"
            " repositories."
        ],
        "stack": [f"{label}: {', '.join(tools.values())}." for label, tools in COMPANY["stack"].items()],
        "timeline": [f"{year}: {note}" for year, note in COMPANY["timeline"].items()],
    }
    return " ".join(listed[name])


def draw_buttons(mail):
    links = [
        ("start", "mail", "Start a project", mail),
        ("portfolio", "folder", "Portfolio", LIVE["portfolio"]),
        ("profile", "document", "Company profile", LIVE["profile"]),
        ("website", "globe", "Website", COMPANY["website"]),
    ]
    return [
        (draw(f"button-{key}", buttons.button(symbol, label, key == "start"), label, resize=False), link)
        for key, symbol, label, link in links
    ]


def draw_social_icons(mail):
    networks = dict(COMPANY["social"])
    if COMPANY["whatsapp"]:
        networks["whatsapp"] = f"https://wa.me/{COMPANY['whatsapp']}"
    icons = [
        (draw(f"social-{key}", buttons.social(key), key.capitalize(), resize=False, themed=False), link)
        for key, link in networks.items()
    ]
    return [*icons, (draw("social-mail", buttons.social("mail"), "Email", resize=False), mail)]


def draw_sections():
    drawn = []
    for name, painter in SECTIONS.items():
        title = COMPANY["headings"][name][0].format(projects=TOTAL, founded=FOUNDED)
        heading = draw(f"heading-{name}", banners.heading(name), title)
        drawn.append((heading, draw(name, painter, describe(name), themed=name != "clients")))
    return drawn


def save_images():
    content = "".join(name + image for name, image in sorted(FILES.items()))
    folder = f"assets/v-{hashlib.sha256(content.encode()).hexdigest()[:8]}"
    if ASSETS.exists():
        shutil.rmtree(ASSETS)
    (ROOT / folder).mkdir(parents=True)
    for name, image in FILES.items():
        (ROOT / folder / name).write_text(image)
    return f"{REMOTE}/{folder}"


def link_row(items, address):
    size = 'height="60"'
    links = [f'<a href="{escape(link)}">{picture(address, size)}</a>' for picture, link in items]
    return "\n".join(['<p align="center">', *links, "</p>"])


def main():
    mail = f"mailto:{COMPANY['email']}?subject={quote('Project inquiry')}"
    hero = draw("hero", banners.hero, f"{COMPANY['name']}. {COMPANY['slogan']}. {COMPANY['pitch']}")
    page_buttons = draw_buttons(mail)
    social_icons = draw_social_icons(mail)
    page_sections = draw_sections()
    invitation = f"{' '.join(COMPANY['closing'])}: {COMPANY['email']}. {COMPANY['address']}"
    closing = draw("closing", banners.closing, invitation)

    address = save_images()
    parts = [
        hero(address),
        link_row(page_buttons, address),
        f'<p align="center">{escape(COMPANY["summary"])}</p>',
    ]
    for heading, body in page_sections:
        parts += [f"<h3>{heading(address)}</h3>", body(address)]
    parts += [f'<a href="{escape(mail)}">{closing(address)}</a>', link_row(social_icons, address)]
    for target in ("README.md", "profile/README.md"):
        (ROOT / target).write_text("\n\n".join(parts) + "\n")


if __name__ == "__main__":
    main()
