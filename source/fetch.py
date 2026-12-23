import html
import json
import os
import re
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
from urllib.parse import quote, unquote, urljoin
from urllib.request import Request, urlopen

SOURCE = Path(__file__).resolve().parent
COMPANY = json.loads((SOURCE / "company.json").read_text())
ICONS = "https://cdn.jsdelivr.net/npm/simple-icons@13/icons/{}.svg"


def download(url, body=None, headers=None):
    request = Request(url, data=body, headers={"User-Agent": "Mozilla/5.0", **(headers or {})})
    with urlopen(request, timeout=40) as response:
        return response.read()


def safe_url(address):
    return quote(unquote(urljoin(COMPANY["website"], html.unescape(address))), safe=":/()")


def graphql(query):
    token = (
        os.environ.get("GITHUB_TOKEN")
        or subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, check=True).stdout.strip()
    )
    result = json.loads(
        download(
            "https://api.github.com/graphql",
            json.dumps({"query": query}).encode(),
            {"Authorization": f"bearer {token}"},
        )
    )
    if "errors" in result:
        raise RuntimeError(result["errors"][0]["message"])
    return result["data"]


def repositories():
    found, cursor = [], ""
    while True:
        after = f', after: "{cursor}"' if cursor else ""
        page = graphql(
            f'{{organization(login:"{COMPANY["github"]}"){{repositories(first:100{after}){{pageInfo{{hasNextPage'
            " endCursor}nodes{name primaryLanguage{name}}}}}"
        )["organization"]["repositories"]
        found += page["nodes"]
        if not page["pageInfo"]["hasNextPage"]:
            return found
        cursor = page["pageInfo"]["endCursor"]


def recent_months(today):
    months = []
    for back in range(12, -1, -1):
        year, month = divmod(today.year * 12 + today.month - 1 - back, 12)
        months.append(f"{year}-{month + 1:02d}")
    return months


def monthly_commits(names, months):
    ranges = " ".join(
        f'm{i}:history(since:"{start}-01T00:00:00Z",until:"{end}-01T00:00:00Z"){{totalCount}}'
        for i, (start, end) in enumerate(zip(months, months[1:]))
    )
    totals = [0] * (len(months) - 1)

    def ask(batch):
        fields = " ".join(
            f'r{i}:repository(owner:"{COMPANY["github"]}",name:"{name}"){{defaultBranchRef{{target{{...on'
            f" Commit{{{ranges}}}}}}}}}"
            for i, name in enumerate(batch)
        )
        return graphql(f"{{{fields}}}")

    with ThreadPoolExecutor(5) as pool:
        for answer in pool.map(ask, [names[i : i + 20] for i in range(0, len(names), 20)]):
            for repository in answer.values():
                if repository["defaultBranchRef"]:
                    for index in range(len(totals)):
                        totals[index] += repository["defaultBranchRef"]["target"][f"m{index}"]["totalCount"]
    return dict(zip(months, totals))


def save_logos(page):
    links = sorted(set(re.findall(r'[^"\']*/client/logo/[^"\']+', page)))
    if not links:
        raise RuntimeError("The website lists no client logos")
    folder = SOURCE / "clients"
    folder.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as temporary:

        def convert(item):
            index, link = item
            original = Path(temporary) / f"{index:03d}"
            original.write_bytes(download(safe_url(link)))
            result = Path(temporary) / f"{index:03d}.webp"
            subprocess.run(
                [
                    "magick",
                    str(original),
                    "-resize",
                    "300x102",
                    "-background",
                    "none",
                    "-gravity",
                    "center",
                    "-extent",
                    "300x102",
                    "-quality",
                    "82",
                    str(result),
                ],
                check=True,
            )
            return result.name, result.read_bytes()

        with ThreadPoolExecutor(8) as pool:
            logos = list(pool.map(convert, enumerate(links, 1)))
    for old in folder.glob("*.webp"):
        old.unlink()
    for name, content in logos:
        (folder / name).write_bytes(content)


def save_icons():
    wanted = (
        {name for tools in COMPANY["stack"].values() for name in tools}
        | set(COMPANY["social"])
        | {"whatsapp"}
    )
    for name in wanted:
        target = SOURCE / "icons" / f"{name}.svg"
        if not target.exists():
            target.write_bytes(download(ICONS.format(name)))


def main():
    page = download(COMPANY["website"]).decode()
    documents = [safe_url(link) for link in re.findall(r'href="([^"]*/documents/[^"]+\.pdf)"', page)]
    found = repositories()
    languages = {}
    for repository in found:
        if repository["primaryLanguage"]:
            name = repository["primaryLanguage"]["name"]
            languages[name] = languages.get(name, 0) + 1
    live = {
        "repositories": len(found),
        "languages": dict(sorted(languages.items(), key=lambda item: -item[1])),
        "commits": monthly_commits([repository["name"] for repository in found], recent_months(date.today())),
        "portfolio": next(link for link in documents if "PORTO" in link.upper()),
        "profile": next(link for link in documents if "COMPRO" in link.upper()),
    }
    save_logos(page)
    save_icons()
    (SOURCE / "live.json").write_text(json.dumps(live, indent=2) + "\n")


main()
