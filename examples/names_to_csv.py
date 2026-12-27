#!/usr/bin/env python3
"""Save one title's names from the Vocnu names library as a CSV glossary.

    python3 names_to_csv.py "Tears of Steel" es > glossary.csv

The CSV has two columns, the name in the original and how it is written in
the language you asked for. Many subtitle and translation tools import a
glossary in this shape. The data is under CC BY-SA 4.0.
"""

import csv
import json
import sys
import urllib.parse
import urllib.request

API = "https://app.vocnu.com/api/v1/names"


def get(url):
    with urllib.request.urlopen(url, timeout=30) as response:
        return json.load(response)


def main():
    if len(sys.argv) != 3:
        sys.exit('Usage: names_to_csv.py "<title>" <language code>')
    wanted, language = sys.argv[1].casefold(), sys.argv[2]

    titles = get(API)["titles"]
    found = [title for title in titles if title["name"].casefold() == wanted]
    if not found:
        close = [title["name"] for title in titles if wanted in title["name"].casefold()]
        sys.exit("No such title. " + ("Close: " + ", ".join(close[:10]) if close else ""))

    key = urllib.parse.quote(found[0]["key"], safe="")
    terms = get(f"{API}/{key}")["title"]["terms"]
    if language not in terms:
        sys.exit("Not in that language. It has: " + ", ".join(sorted(terms)))

    out = csv.writer(sys.stdout)
    out.writerow(["source", language])
    for term in terms[language]:
        out.writerow([term["source"], term["rendering"]])


if __name__ == "__main__":
    main()
