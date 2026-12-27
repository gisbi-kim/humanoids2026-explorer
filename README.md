# Humanoids 2026 Paper Explorer

Browse all **150 paper presentations** listed for the [2026 IEEE-RAS 25th International Conference on Humanoid Robots](https://2026.ieee-humanoids.org/) in Santa Clara, California. The conference ran December 6–9. The technical paper sessions took place December 8–9. Times are local to Santa Clara (PST).

## Coverage

The [official PaperCept programme](https://ras.papercept.net/conferences/conferences/ICHR26/program/) is dated December 14, 2026 and marked tentative. This snapshot was checked on December 27, 2026.

| Day | Oral | Interactive | Total |
| --- | ---: | ---: | ---: |
| [December 8](https://ras.papercept.net/conferences/conferences/ICHR26/program/ICHR26_ContentListWeb_3.html) | 12 | 63 | 75 |
| [December 9](https://ras.papercept.net/conferences/conferences/ICHR26/program/ICHR26_ContentListWeb_4.html) | 12 | 63 | 75 |
| **Total** | **24** | **126** | **150** |

The eight paper sessions include four oral and four interactive sessions. Interactive papers share the time slot of their session. Workshops, keynotes, panels, and other non-paper events are excluded. The programme count covers presentations. It cannot be used to infer the acceptance rate or the number of accepted conference submissions.

## Data and verification

`data.json` includes public titles, programme identifiers, author names in publication order, affiliations, keywords, session details, and links to the official programme entries. Names are displayed in given-name-first order. Affiliations are distinct strings per paper, with source spellings retained. Different spellings of an institution can appear separately. Abstracts and full papers are excluded.

The build checks all four daily programmes and compares every paper reference with the [author index](https://ras.papercept.net/conferences/conferences/ICHR26/program/ICHR26_AuthorIndexWeb.html) and the [keyword index](https://ras.papercept.net/conferences/conferences/ICHR26/program/ICHR26_KeywordIndexWeb.html). The snapshot matches 738 author credits and 436 keyword assignments across 114 keyword labels. Programme codes with gaps are preserved.

## Rebuild and preview

With Python 3.10 or later, run these commands in the repository directory.

```sh
python -m pip install beautifulsoup4==4.14.3
python build.py
python -m http.server 8000
```

Open [localhost:8000](http://localhost:8000/). The build reads public HTML in memory and writes only the selected metadata. If the programme revision or counts change, review the source and update the validation checks before publishing a new snapshot.

## Using the explorer

[Open the explorer](https://gisbi-kim.github.io/humanoids2026-explorer/) · [All conferences](https://gisbi-kim.github.io/conference-explorers/) · [Trends](https://gisbi-kim.github.io/humanoids2026-explorer/#trends)

Use the search box to match every entered word across the public metadata. Choose a filter or select a name, session or chart bar to narrow the list. Copy link preserves the view and filters. Bookmarks are kept in this browser only. CSV exports all matching rows across pages.

The charts count distinct records per exact label. Names can have variants or refer to different people. Title terms are lowercased words with a common-word exclusion list. Counts reflect the indexed snapshot. They do not estimate acceptance rates.

The static frontend uses `index.html`, `style.css`, `app.js`, the APRL theme and mascot, and `data.json`. GitHub Pages serves the root of `main`. To verify a refresh, compare the total and session filters with the source, test search and bookmarks, and check that the row count of a filtered CSV matches the displayed total.
