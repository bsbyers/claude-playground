"""F8 / RQ6 — Why does 'Selbstbestimmung' spike? Three senses: national (CH 2018 initiative), data (informationelle S.),
identity / body (2024 Selbstbestimmungsgesetz; assisted dying, reproduction). Wikipedia pageviews (de) + Swiss parliament speeches by sense."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs
import json
import re
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from viz import TEXT, TEXT2, frame, save

ROOT = Path(__file__).parents[1]
C = ROOT / "data/clean"
SENSE_COL = {"national / political": "#6a4ce2", "data / informational": "#ec4647", "personal / body / identity": "#f2a600", "other": "#c8c8c8"}
ART = {"Eidgenössische Volksinitiative «Schweizer Recht statt fremde Richter (Selbstbestimmungsinitiative)»": "national / political",
       "Informationelle Selbstbestimmung": "data / informational",
       "Gesetz über die Selbstbestimmung in Bezug auf den Geschlechtseintrag": "personal / body / identity"}
RULES = [("national / political", r"selbstbestimmungs-?initiative|fremde richter"),
         ("data / informational", r"informationell|daten|digital|privatsphäre|überwachung|e-id|elektronisch"),
         ("national / political", r"selbstbestimmungsinitiative|fremde richter|völkerrecht|souverän|direkte[n]? demokratie|volksrechte|"
                                  r"\beu\b|europäisch|rahmenabkommen|landesrecht|bundesverfassung|unabhängigkeit|selbstbestimmungsrecht der völker|"
                                  r"völker\b|völkerrecht|nationalstaat|staaten|uno|fremde|demokratie|föderal|kantone|des landes|unser(es)? land|schweiz\b|"
                                  r"kosovo|unabhängig|sicherheitspolitik|brüssel|verträge"),
         ("personal / body / identity", r"geschlecht|sexuell|sterbe|suizid|abtreibung|schwangerschaft|fortpflanzung|behindert|behinderung|patient|"
                             r"körper|gesundheit|pflege|alter|kinder|frauen|\behe|heirat|paare?|opfer|familie|versichert|transgender|organspende|"
                             r"lebensende|medizin|persönlich|würde|inklusion|betreuung|erwachsenenschutz|name|der frau|vorsorge|assistenz")]


def sense(text):
    t = re.sub(r"<[^>]+>", " ", text or "")
    hits = [m.start() for m in re.finditer(r"selbstbestimm", t, re.I)]
    win = " ".join(t[max(0, h - 300): h + 300] for h in hits) or t
    if re.search(RULES[0][1], win, re.I):
        return "national / political"
    scores = {}
    for lab, rx in RULES[1:]:
        scores[lab] = scores.get(lab, 0) + len(re.findall(rx, win, re.I))
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "other"


def main():
    w = pd.read_csv(C / "wiki_pageviews.csv")
    w = w[(w.lang == "de") & w.term.isin(ART)].copy()
    w["date"] = pd.to_datetime(w.period.astype(str), format="%Y%m%d")
    tr = json.loads((ROOT / "data/raw/swiss/tr_DE_Selbstbestimmung.json").read_text())
    sp = pd.DataFrame([dict(year=int(str(x["MeetingDate"])[:4]), lang=x["LanguageOfText"], sense=sense(x.get("Text"))) for x in tr])
    sp = sp[sp.lang == "DE"]
    fig, axes = plt.subplots(2, 1, figsize=(12.5, 8.6), gridspec_kw=dict(height_ratios=[1.25, 1], hspace=0.45))
    ax = axes[0]
    rows = []
    for art, s in ART.items():
        x = w[w.term == art].set_index("date")["count"].resample("W").sum()
        x = x[x > 0]
        ax.plot(x.index, x.values, color=SENSE_COL[s], lw=1.3)
        rows += [dict(series=f"wiki:{s}", date=str(k.date()), value=int(v)) for k, v in x.items()]
    ax.set_yscale("log"); ax.set_ylabel("weekly page views (log)")
    ev = [("2018-11-25", "Swiss vote on the\nSelbstbestimmungsinitiative\n(66% No)", 0.97),
          ("2018-05-25", "GDPR applies", 0.62), 
          ("2024-04-12", "Bundestag passes\nSelbstbestimmungsgesetz", 0.97), ("2024-11-01", "in force", 0.65)]
    for d, lab, yy in ev:
        ax.axvline(pd.Timestamp(d), color="#bdbdbd", lw=0.7, zorder=0)
        ax.text(pd.Timestamp(d), yy, " " + lab, transform=ax.get_xaxis_transform(), fontsize=9, color=TEXT2, va="top")
    ax.set_title("German Wikipedia: three articles, three senses of 'Selbstbestimmung' (the bare word redirects to 'Autonomie')", fontsize=11)
    for i, (s, c) in enumerate(list(SENSE_COL.items())[:3]):
        ax.text(0.62, 0.22 - i * 0.065, "━ " + {"national / political": "national: Selbstbestimmungsinitiative (CH)",
                                              "data / informational": "data: Informationelle Selbstbestimmung",
                                              "personal / body / identity": "identity: Selbstbestimmungsgesetz (DE)"}[s], color=c, transform=ax.transAxes, fontsize=10, va="top")
    ax = axes[1]
    pv = sp.groupby(["year", "sense"]).size().unstack(fill_value=0).reindex(columns=list(SENSE_COL), fill_value=0).loc[1999:2026]
    bottom = np.zeros(len(pv))
    for s in SENSE_COL:
        ax.bar(pv.index, pv[s].values, bottom=bottom, color=SENSE_COL[s], width=0.8, edgecolor="white", linewidth=0.8, label=s)
        bottom += pv[s].values
    ax.set_title("Swiss parliament: German-language speeches using 'Selbstbestimmung', by sense of the surrounding text", fontsize=11)
    ax.set_ylabel("speeches per year"); ax.set_xlim(1998.4, 2026.6)
    ax.legend(loc="upper left", fontsize=10, ncols=4)
    for y, lab in [(2018, "initiative\ndebate + vote"), (2014, "")]:
        if lab:
            ax.annotate(lab, (y, pv.loc[y].sum()), xytext=(y - 9, pv.values.sum(1).max() * 0.7), fontsize=9.5, color=TEXT2,
                        arrowprops=dict(arrowstyle="-", color="#9a9a9a", lw=0.6))
    rows += [dict(series=f"swiss_speeches:{s}", date=str(y), value=int(v)) for y, r in pv.iterrows() for s, v in r.items()]
    tot = pv.sum()
    frame(fig, "'Selbstbestimmung' is three words wearing one coat: it spikes for a Swiss sovereignty vote (2018) and a German\n"
               "gender-identity law (2024–25); in Swiss debate the personal sense (care, body, disability) is the most common",
          f"Swiss speeches 1999–2026 by sense (rules on ±300 characters around the word; hand-audited 19/20 correct; n={len(sp)}): national {tot['national / political']}, "
          f"personal/body/identity {tot['personal / body / identity']}, data {tot['data / informational']}, other {tot['other']}.",
          "Sources: Wikimedia pageviews API (de.wikipedia, user agents, Jul 2015–Dec 2026); Swiss Parliament transcripts (Amtliches Bulletin, "
          "German-language speeches). Event dates verified (see FINDINGS §Verification).")
    save(fig, "F8_selbstbestimmung_spikes", pd.DataFrame(rows))
    print(pv.tail(12).to_string()); print(tot)


if __name__ == "__main__":
    main()
