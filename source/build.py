import hashlib
import shutil
from html import escape
from urllib.parse import quote

import panels
from kit import COMPANY, LIVE, ROOT, THEMES, render

ASSETS = ROOT / "assets"
REMOTE = f"https://raw.githubusercontent.com/{COMPANY['github']}/.github/main"
SMALL = ["(max-width: 600px)", "(min-width: 768px) and (max-width: 1011px)"]
DARK = "(prefers-color-scheme: dark)"
ORDER = ["services", "clients", "projects", "process", "record", "pulse", "stack", "timeline"]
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
            f"Logos of {len(panels.LOGOS)} clients, including Isuzu, Suzuki, Bio Farma, Paragon, Atlas Copco,"
            " BNI, and Telkomsigma."
        ],
        "projects": [f"{title}: {note}" for _, title, note, _ in COMPANY["projects"]],
        "process": [f"{index}. {title}: {note}" for index, (title, note) in enumerate(COMPANY["process"], 1)],
        "record": (
            [f"{panels.TOTAL} projects."]
            + [f"{label}: {count}." for label, count in COMPANY["sectors"].items()]
        ),
        "pulse": [
            f"{sum(LIVE['commits'].values()):,} commits in 12 months across {LIVE['repositories']}"
            " repositories."
        ],
        "stack": [f"{label}: {', '.join(tools.values())}." for label, tools in COMPANY["stack"].items()],
        "timeline": [f"{year}: {note}" for year, note in COMPANY["timeline"].items()],
    }
    return " ".join(listed[name])


def main():
    mail = f"mailto:{COMPANY['email']}?subject={quote('Project inquiry')}"
    top = draw("hero", panels.hero, f"{COMPANY['name']}. {COMPANY['slogan']}. {COMPANY['pitch']}")
    links = [
        ("start", "mail", "Start a project", mail),
        ("portfolio", "folder", "Portfolio", LIVE["portfolio"]),
        ("profile", "document", "Company profile", LIVE["profile"]),
        ("website", "globe", "Website", COMPANY["website"]),
    ]
    buttons = [
        (draw(f"button-{key}", panels.button(symbol, label, key == "start"), label, resize=False), link)
        for key, symbol, label, link in links
    ]
    networks = dict(COMPANY["social"])
    if COMPANY["whatsapp"]:
        networks["whatsapp"] = f"https://wa.me/{COMPANY['whatsapp']}"
    icons = [
        (draw(f"social-{key}", panels.social(key), key.capitalize(), resize=False, themed=False), link)
        for key, link in networks.items()
    ]
    icons.append((draw("social-mail", panels.social("mail"), "Email", resize=False), mail))
    sections = []
    for name in ORDER:
        title = COMPANY["headings"][name][0].format(projects=panels.TOTAL, founded=panels.FOUNDED)
        sections.append((
            draw(f"heading-{name}", panels.heading(name), title),
            draw(name, getattr(panels, name), describe(name), themed=name != "clients"),
        ))
    end = draw(
        "closing", panels.closing, f"{' '.join(COMPANY['closing'])}: {COMPANY['email']}. {COMPANY['address']}"
    )

    digest = hashlib.sha256(
        "".join(name + content for name, content in sorted(FILES.items())).encode()
    ).hexdigest()[:8]
    folder = f"assets/v-{digest}"
    if ASSETS.exists():
        shutil.rmtree(ASSETS)
    (ROOT / folder).mkdir(parents=True)
    for name, content in FILES.items():
        (ROOT / folder / name).write_text(content)

    address = f"{REMOTE}/{folder}"

    def row(items, height):
        return (
            '<p align="center">\n'
            + "\n".join(
                f'<a href="{escape(link)}">{picture(address, f"""height="{height}" """.strip())}</a>'
                for picture, link in items
            )
            + "\n</p>"
        )

    parts = [top(address), row(buttons, 60), f'<p align="center">{escape(COMPANY["summary"])}</p>']
    for title, body in sections:
        parts += [f"<h3>{title(address)}</h3>", body(address)]
    parts += [f'<a href="{escape(mail)}">{end(address)}</a>', row(icons, 60)]
    for target in ("README.md", "profile/README.md"):
        (ROOT / target).write_text("\n\n".join(parts) + "\n")


main()
