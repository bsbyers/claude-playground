"""Swiss Parliament open data (ws.parlament.ch OData).

1. Business items (motions, postulates, interpellations, bills…) in DE, FR and IT. Each item has the same
   ID in all three languages, i.e. professional document-level translations → trilingual alignment.
2. Transcripts (Amtliches Bulletin speeches, 1999 →) are in the language spoken; we fetch hits per term
   (substring match, so compounds count: 'Selbstbestimmungsinitiative' ⊂ 'Selbstbestimmung') and the
   number of speeches per year per spoken language as denominator.
The WAF rejects %24-encoded '$' — URLs are built by hand.
"""
import json
import sys
import time
from pathlib import Path
from urllib.parse import quote

import requests

sys.path.insert(0, str(Path(__file__).parent))
from common import RAW  # noqa: E402

B = "https://ws.parlament.ch/odata.svc"
HDR = {"User-Agent": "Mozilla/5.0 (research-client)"}
OUT = RAW / "swiss"
OUT.mkdir(parents=True, exist_ok=True)

TRANSCRIPT_TERMS = {
    "DE": ["Selbstbestimmung", "Souveränität", "Mündigkeit", "Mitbestimmung", "Handlungsfähigkeit", "Entscheidungsfreiheit",
           "Entscheidungsgewalt", "Entscheidungsbefugnis", "Eigenverantwortung", "Selbstverantwortung", "Autonomie",
           "digitale Souveränität", "digitalen Souveränität", "Datensouveränität", "künstliche Intelligenz", "künstlichen Intelligenz",
           "KI-Agent", "Handlungsmacht"],
    "FR": ["souveraineté", "autodétermination", "autonomie", "libre arbitre", "liberté de choix", "pouvoir de décision",
           "capacité d'agir", "pouvoir d'agir", "émancipation", "cogestion", "autogestion", "responsabilité individuelle",
           "souveraineté numérique", "intelligence artificielle", "agents IA"],
    "IT": ["sovranità", "autodeterminazione", "autonomia", "sovranità digitale", "intelligenza artificiale"],
}


def fetch(url, tries=6):
    for i in range(tries):
        try:
            r = requests.get(url, headers=HDR, timeout=(20, 120))
            if r.status_code == 200 and r.text.lstrip().startswith("{"):
                return r.json()["d"]
            err = r.text[:120]
        except Exception as e:
            err = repr(e)[:120]
        time.sleep(10 * (i + 1))
    raise RuntimeError(f"{url}: {err}")


def esc(s):
    return quote(s.replace("'", "''"), safe="")


def businesses():
    sel = "ID,Language,Title,SubmittedText,ReasonText,InitialSituation,SubmissionDate,BusinessTypeName,TagNames"
    for lang in ("DE", "FR", "IT"):
        p = OUT / f"business_{lang}.jsonl"
        if p.exists():
            continue
        rows, last = [], 0
        while True:  # keyset pagination: deep $skip offsets take >80 s per page server-side
            d = fetch(f"{B}/Business?$top=1000&$filter=Language%20eq%20'{lang}'%20and%20ID%20gt%20{last}"
                      f"&$format=json&$select={sel}&$orderby=ID")
            for x in d:
                x.pop("__metadata", None)
            rows += d
            print("  page", lang, len(rows), flush=True)
            if len(d) < 1000:
                break
            last = d[-1]["ID"]
        p.write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in rows))
        print("business", lang, len(rows), flush=True)


def transcripts():
    for lang, terms in TRANSCRIPT_TERMS.items():
        for t in terms:
            p = OUT / f"tr_{lang}_{t.replace(' ', '_').replace(chr(39), '')}.json"
            if p.exists():
                continue
            rows, skip = [], 0
            while True:
                d = fetch(f"{B}/Transcript?$top=1000&$skip={skip}&$filter=Language%20eq%20'DE'%20and%20substringof('{esc(t)}',Text)"
                          f"&$format=json&$select=ID,MeetingDate,LanguageOfText,CouncilName,ParlGroupAbbreviation,Text")
                for x in d:
                    x.pop("__metadata", None)
                rows += d
                skip += 1000
                if len(d) < 1000:
                    break
            p.write_text(json.dumps(rows, ensure_ascii=False))
            print("transcript", lang, t, len(rows), flush=True)
    p = OUT / "tr_totals.json"
    if not p.exists():
        tot = {}
        for y in range(1999, 2027):
            for lang in ("DE", "FR", "IT"):
                url = (f"{B}/Transcript/$count?$filter=Language%20eq%20'DE'%20and%20LanguageOfText%20eq%20'{lang}'"
                       f"%20and%20startswith(MeetingDate,'{y}')")
                r = requests.get(url, headers=HDR, timeout=300)
                tot[f"{y}-{lang}"] = int(r.text) if r.text.strip().isdigit() else None
            print("totals", y, {k: v for k, v in tot.items() if k.startswith(str(y))}, flush=True)
        p.write_text(json.dumps(tot))


if __name__ == "__main__":
    businesses()
    transcripts()
