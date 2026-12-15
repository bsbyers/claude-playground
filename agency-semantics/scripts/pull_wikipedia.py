"""Wikipedia pageviews (user agent, all-access), daily, Jul 2015 → 14 Dec 2026, per language edition.
Titles are resolved through redirects with the MediaWiki API first. Output: data/clean/wiki_pageviews.csv
"""
import sys
from pathlib import Path
from urllib.parse import quote

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from common import get, write_tidy  # noqa: E402

ARTICLES = {
    "de": ["Selbstbestimmung", "Informationelle Selbstbestimmung", "Digitale Souveränität", "Mündigkeit", "Mitbestimmung",
           "Souveränität", "Handlungsfähigkeit", "Entscheidungsfreiheit", "Selbstbestimmungsgesetz", "Selbstbestimmungsinitiative",
           "Datensouveränität", "Agentische künstliche Intelligenz", "KI-Agent", "Intelligenter Agent", "Nachhaltigkeit", "Autonomie"],
    "fr": ["Souveraineté numérique", "Souveraineté", "Autodétermination", "Libre arbitre", "Agentivité", "Pouvoir d'agir",
           "Agent intelligent", "IA agentique", "Autonomie", "Développement durable", "Émancipation", "Droit des peuples à disposer d'eux-mêmes"],
    "en": ["Agency (sociology)", "Agency (philosophy)", "Self-determination", "Digital sovereignty", "Sovereignty", "Intelligent agent",
           "Agentic AI", "AI agent", "Sovereign AI", "Data sovereignty", "Sustainability", "Codetermination", "Informational self-determination"],
    "it": ["Autodeterminazione", "Sovranità digitale", "Sovranità"],
}


def resolve(lang, title):
    import os
    if os.environ.get("NORESOLVE") == "1":  # MediaWiki API throttles this egress IP; exact titles only
        try:
            return _resolve_cached_only(lang, title)
        except Exception:
            return title + " [unresolved]"
    try:
        return _resolve(lang, title)
    except RuntimeError:
        return title + " [unresolved]"


def _resolve_cached_only(lang, title):
    import common
    old = common.OFFLINE
    common.OFFLINE = True
    try:
        return _resolve(lang, title)
    finally:
        common.OFFLINE = old


def _resolve(lang, title):
    d = get("wikiapi", f"https://{lang}.wikipedia.org/w/api.php",
            {"action": "query", "titles": title, "redirects": 1, "format": "json"}, min_interval=1.0, backoff=20, retries=2)
    pages = d["query"]["pages"]
    pid, page = next(iter(pages.items()))
    return None if pid == "-1" else page["title"]


def main():
    rows, log = [], []
    for lang, titles in ARTICLES.items():
        for t in titles:
            r = resolve(lang, t)
            log.append(dict(lang=lang, requested=t, resolved=r))
            if not r:
                continue
            r = r.replace(" [unresolved]", "")
            url = (f"https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/{lang}.wikipedia/all-access/user/"
                   f"{quote(r.replace(' ', '_'), safe='')}/daily/20150701/20261214")
            try:
                d = get("wikipv", url, min_interval=1.0, backoff=30)
            except RuntimeError as e:
                print("no views", lang, r, str(e)[:80])
                continue
            for it in d["items"]:
                rows.append(dict(source="wikipedia", lang=lang, country="", term=r, period=it["timestamp"][:8],
                                 count=it["views"], total=None, rate=None, requested=t))
            print(lang, t, "->", r, len(d["items"]), flush=True)
    pd.DataFrame(log).to_csv(Path(__file__).parents[1] / "data/clean/wiki_titles.csv", index=False)
    write_tidy(pd.DataFrame(rows), "wiki_pageviews.csv")


if __name__ == "__main__":
    main()
