"""Rebuild Humanoids 2026 programme metadata from public PaperCept HTML."""

import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from urllib.request import urlopen

from bs4 import BeautifulSoup


BASE = "https://ras.papercept.net/conferences/conferences/ICHR26/program/"
SNAPSHOT = "Last updated on December 14, 2026"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def text(node):
    return " ".join(node.get_text(" ", strip=True).split())


def load(page):
    with urlopen(BASE + page, timeout=45) as response:
        # PaperCept specifies this charset in the HTML meta element.
        soup = BeautifulSoup(response.read().decode("windows-1252"), "html.parser")
    check("Humanoids 2026" in text(soup.title) and SNAPSHOT in text(soup),
          f"Unexpected source or revised programme: {page}")
    return soup


def full_name(name):
    # Preserve diacritics, capitalization and name components as published.
    family, comma, given = name.partition(", ")
    return f"{given} {family}" if comma else name


def read_day(day, author_refs, keyword_refs):
    filename = f"ICHR26_ContentListWeb_{day}.html"
    soup = load(filename)
    date = 5 + day
    check(f"December {date}, 2026" in text(soup.title), filename)
    rows = []
    for table in soup.select("table.trk"):
        headers = table.select("tr.pHdr")
        if not headers:
            continue
        session_rows = table.select("tr.sHdr")
        code = text(session_rows[0].select_one("a[name]"))
        room = text(session_rows[0].select_one("td.r")).rsplit(", ", 1)[0]
        session = text(session_rows[1].select_one("a"))
        check(re.fullmatch(r"(Oral|Interactive) [1-4]", session), session)

        grouped = defaultdict(list)
        for row in table.select("tr[data-paper-anchor]"):
            grouped[row["data-paper-anchor"]].append(row)
        for header in headers:
            anchor = header["data-paper-anchor"]
            link = filename + "#" + anchor
            check(header.select_one("a[name]")["name"] == anchor, link)
            start_end, paper_id = text(header).split(", Paper ")
            check(re.fullmatch(r"\d\d:\d\d-\d\d:\d\d", start_end), link)
            check(paper_id.startswith(code + "."), link)
            authors, affiliations, keywords, titles = [], [], [], []
            for row in grouped[anchor]:
                titles.extend(text(t) for t in row.select(".pTtl"))
                if "author-row" in row.get("class", []):
                    author, institution = row.select("td")
                    authors.append(full_name(text(author)))
                    affiliations.append(text(institution))
                    author_refs[(text(author), link, paper_id)] += 1
                for keyword in row.select('a[href^="ICHR26_KeywordIndexWeb.html#"]'):
                    keywords.append(text(keyword))
                    keyword_refs[(text(keyword), link, paper_id)] += 1
            check(len(titles) == 1 and authors and all(authors + affiliations + titles), link)
            item = {
                "id": paper_id,
                "title": titles[0],
                "authors": authors,
                "affiliations": list(dict.fromkeys(affiliations)),
                "session": session,
                "code": code,
                "date": f"2026-12-{date:02d}",
                "time": start_end.replace("-", "–"),
                "room": room,
                "type": session.split()[0],
                "url": BASE + link,
            }
            if keywords:
                item["keywords"] = keywords
            rows.append(item)
    check(len(rows) == len(soup.select(".pTtl")) == len(soup.select("tr.pHdr")), filename)
    return rows


def verify_index(name, references):
    soup = load(f"ICHR26_{name}IndexWeb.html")
    indexed = Counter()
    for table in soup.select("table"):
        label = None
        for row in table.select("tr"):
            # Authors with multiple submissions span consecutive rows.
            heading = row.select_one("td:first-child a[name]")
            if heading:
                label = text(heading)
            for link in row.select('a[href^="ICHR26_ContentListWeb_"]'):
                if "." in text(link):  # exclude chairs and other session-level links
                    indexed[(label, link["href"], text(link))] += 1
    check(indexed == references, f"{name} index mismatch: "
          f"{(indexed - references).most_common(3)} / {(references - indexed).most_common(3)}")


def main():
    author_refs, keyword_refs = Counter(), Counter()
    papers = []
    for day in range(1, 5):
        papers += read_day(day, author_refs, keyword_refs)
    verify_index("Author", author_refs)
    verify_index("Keyword", keyword_refs)
    for field in ("id", "title", "url"):
        check(len({p[field].casefold() for p in papers}) == len(papers), f"Duplicate {field}")
    counts = Counter(p["type"] for p in papers)
    check(counts == {"Oral": 24, "Interactive": 126}, counts)
    check(len({p["code"] for p in papers}) == 8, "Unexpected session count")
    payload = json.dumps(papers, ensure_ascii=False, indent=2) + "\n"
    Path(__file__).with_name("data.json").write_text(payload, encoding="utf-8", newline="\n")
    print(f"{len(papers)} papers, {counts['Oral']} oral, {counts['Interactive']} interactive")
    print(f"Matched {sum(author_refs.values())} author and {sum(keyword_refs.values())} keyword links")


if __name__ == "__main__":
    main()
