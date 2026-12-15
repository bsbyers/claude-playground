"""RQ5 / F7: how professional translators render the ladder words (Europarl EN–DE–FR triples).

For each source term (EN→DE/FR and DE→EN/FR) every aligned sentence is assigned to the first
matching rendering category (ordered regexes; 'other / paraphrase' if none). Entropy H (bits) of
that distribution and its 'effective number of renderings' 2^H are the headline numbers.
Output: data/clean/europarl_renderings.csv, data/clean/europarl_entropy.csv, data/clean/europarl_examples.csv
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs
import gzip
import math
import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).parents[1]
ORG = re.compile(r"agentur|behörde|einrichtung|\bamt\b|stelle\b|agence|office\b|organisme", re.I)

# source term → (source lang, source regex, {target lang: [(label, regex), ...]})
SPEC = {
    "self-determination": ("en", r"self-determination", {
        "de": [("Selbstbestimmung(srecht)", r"selbstbestimm"), ("Autonomie", r"autonom"), ("Unabhängigkeit", r"unabhängig"),
               ("Eigenständigkeit/Selbständigkeit", r"eigenständig|selbsts?tändig"), ("Selbstverwaltung", r"selbstverwalt")],
        "fr": [("autodétermination", r"autodétermin"), ("disposer d'eux-mêmes", r"disposer d.eux-mêmes"), ("autonomie", r"autonom"), ("indépendance", r"indépendan")]}),
    "autonomy": ("en", r"\bautonom(y|ies)\b", {
        "de": [("Autonomie", r"autonom"), ("Unabhängigkeit", r"unabhängig"), ("Eigenständigkeit/Selbständigkeit", r"eigenständig|selbsts?tändig"),
               ("Selbstbestimmung", r"selbstbestimm"), ("Selbstverwaltung", r"selbstverwalt"), ("Handlungs-/Entscheidungsfreiheit, Spielraum", r"handlungsfreiheit|entscheidungsfreiheit|spielraum")],
        "fr": [("autonomie", r"autonom"), ("indépendance", r"indépendan"), ("autodétermination", r"autodétermin"), ("marge de manœuvre", r"marge")]}),
    "sovereignty": ("en", r"\bsovereignty\b", {
        "de": [("Souveränität", r"souverän"), ("Hoheit(srechte)", r"hoheit"), ("Unabhängigkeit", r"unabhängig"), ("Selbstbestimmung", r"selbstbestimm"), ("Autonomie", r"autonom")],
        "fr": [("souveraineté", r"souverain"), ("indépendance", r"indépendan"), ("autonomie", r"autonom")]}),
    "empowerment / empower": ("en", r"\bempower(ment|ing|s|ed)?\b", {
        "de": [("Empowerment (loan)", r"empowerment"), ("Stärkung / stärken", r"stärk"), ("Befähigung / befähigen", r"befähig"), ("Teilhabe", r"teilhabe"),
               ("Ermächtigung / ermächtigen", r"ermächtig"), ("Befugnis / befugt", r"befug"), ("Selbstbestimmung / Eigenverantwortung", r"selbstbestimm|eigenverantwort"),
               ("Handlungsfähigkeit", r"handlungsfähig"), ("in die Lage versetzen", r"in die lage")],
        "fr": [("empowerment (loan)", r"empowerment"), ("autonomisation", r"autonomis"), ("renforcement / renforcer", r"renforc"), ("habiliter", r"habilit"),
               ("responsabilisation", r"responsabilis"), ("donner (les moyens / le pouvoir)", r"donner|moyens"), ("émancipation", r"émancip"), ("pouvoir", r"pouvoir")]}),
    "freedom of choice": ("en", r"freedom of choice|freedom to choose", {
        "de": [("Wahlfreiheit", r"wahlfreiheit"), ("Entscheidungsfreiheit", r"entscheidungsfreiheit"), ("freie Wahl / frei wählen", r"freie?n? wahl|frei (zu )?wähl|frei entscheid"), ("Freiheit", r"freiheit")],
        "fr": [("liberté de choix / libre choix", r"liberté de choi|libre choix|liberté du choix"), ("choisir librement", r"choisir librement|librement choisi|liberté de choisir"), ("liberté", r"liberté")]}),
    "co-determination": ("en", r"co-?determination", {
        "de": [("Mitbestimmung", r"mitbestimm"), ("Mitentscheidung", r"mitentscheid"), ("Mitwirkung / Mitsprache", r"mitwirk|mitsprache"), ("Beteiligung", r"beteilig")],
        "fr": [("cogestion", r"cogestion"), ("codétermination", r"codétermination"), ("codécision", r"codécision"), ("participation", r"participation")]}),
    "decision-making power": ("en", r"decision-making powers?|decision-making authority", {
        "de": [("Entscheidungsbefugnis(se)", r"entscheidungsbefugnis"), ("Entscheidungsgewalt", r"entscheidungsgewalt"), ("Entscheidungskompetenz", r"entscheidungskompetenz|entscheidungszuständig"),
               ("Entscheidungsmacht", r"entscheidungsmacht"), ("Befugnisse / Kompetenzen", r"befugnis|kompetenz|zuständigkeit")],
        "fr": [("pouvoir(s) de décision", r"pouvoirs? de décision"), ("pouvoir décisionnel", r"pouvoirs? décisionn"), ("compétences", r"compétence"), ("pouvoir(s)", r"pouvoir")]}),
    "capacity to act": ("en", r"(ability|capacity|power) to act", {
        "de": [("Handlungsfähigkeit", r"handlungsfähig"), ("Fähigkeit zu handeln", r"fähigkeit,? zu handeln|fähig,? zu handeln"), ("Handlungsspielraum", r"handlungsspielraum"), ("Aktionsfähigkeit", r"aktionsfähig")],
        "fr": [("capacité d'action", r"capacité d.action"), ("capacité / pouvoir d'agir", r"capacité d.agir|pouvoir d.agir|capable d.agir"), ("capacité d'intervention", r"capacité d.intervention")]}),
    "emancipation": ("en", r"emancipat", {
        "de": [("Emanzipation", r"emanzip"), ("Befreiung", r"befrei"), ("Gleichstellung", r"gleichstell"), ("Selbstbestimmung", r"selbstbestimm")],
        "fr": [("émancipation", r"émancip"), ("libération", r"libér"), ("autonomisation", r"autonomis")]}),
    # ---- German sources: Matthias's words ----
    "Souveränität": ("de", r"souveränität", {
        "en": [("sovereignty", r"sovereignt"), ("sovereign", r"sovereign"), ("independence", r"independen"), ("self-determination", r"self-determination"), ("autonomy", r"autonom")],
        "fr": [("souveraineté", r"souverainet"), ("souverain", r"souverain"), ("indépendance", r"indépendan"), ("autonomie", r"autonom")]}),
    "Autonomie": ("de", r"\bautonomie", {
        "en": [("autonomy", r"autonom"), ("independence", r"independen"), ("self-government", r"self-govern"), ("self-determination", r"self-determination"), ("freedom", r"freedom")],
        "fr": [("autonomie", r"autonom"), ("indépendance", r"indépendan"), ("autodétermination", r"autodétermin"), ("liberté", r"libert")]}),
    "Selbstbestimmung": ("de", r"selbstbestimm", {
        "en": [("self-determination", r"self-determination"), ("autonomy", r"autonom"), ("self-government", r"self-govern"), ("independence", r"independen"),
               ("freedom / free to decide", r"freedom|free to"), ("(own) choice / decide", r"choice|choose|decide")],
        "fr": [("autodétermination", r"autodétermin"), ("disposer d'eux-mêmes", r"disposer d.eux-mêmes"), ("autonomie", r"autonom"), ("liberté / libre", r"libert|libre"), ("indépendance", r"indépendan")]}),
    "Mündigkeit / mündig": ("de", r"\b(un)?mündig", {
        "en": [("mature / maturity", r"matur"), ("responsible", r"responsib"), ("informed / well-informed", r"informed"), ("adult / grown-up", r"adult|grown-up|grown up"),
               ("emancipated", r"emancipat"), ("empowered", r"empower"), ("of age / majority", r"of age|majority"), ("critical / independent", r"critical|independen|autonom")],
        "fr": [("responsable", r"responsab"), ("adulte / majeur", r"adulte|majeur"), ("informé / averti", r"informé|averti|éclairé"), ("mature / maturité", r"matur"),
               ("émancipé", r"émancip"), ("autonome", r"autonom")]}),
    "Entscheidungsfreiheit": ("de", r"entscheidungsfreiheit", {
        "en": [("freedom of choice", r"freedom of choice|freedom to choose"), ("free choice / free to choose", r"free choice|free to (choose|decide)"),
               ("freedom to decide / of decision", r"freedom to decide|freedom of decision|decision-making freedom"), ("choice", r"choice|choose"), ("discretion / latitude", r"discretion|latitude|leeway")],
        "fr": [("liberté de choix / libre choix", r"liberté de choi|libre choix|liberté du choix"), ("liberté de décision / décider", r"liberté de décision|liberté de décider|libres? de décider"),
               ("choisir / choix", r"choisir|choix"), ("liberté", r"libert")]}),
    "Handlungsfähigkeit": ("de", r"handlungsfähig", {
        "en": [("ability to act", r"(capacity|ability|power) to act"), ("able to act", r"(capable|able) (of acting|to act)"),
               ("effective(ness)", r"effectiv"), ("capacity for action", r"capacity for action|capacity of action"), ("capacity (other)", r"capacit|abilit|capable|able")],
        "fr": [("capacité d'action", r"capacité d.action"), ("capacité d'agir", r"capacité d.agir|pouvoir d.agir|capables? d.agir|agir"), ("efficace", r"effica"), ("capacité (autre)", r"capacit|capable")]}),
    "Mitbestimmung": ("de", r"mitbestimm", {
        "en": [("co-determination", r"co-?determination"), ("codecision", r"co-?decision"), ("participation", r"participat"), ("consultation / involvement", r"consult|involv"), ("say", r"\bsay\b")],
        "fr": [("cogestion", r"cogestion"), ("codétermination", r"codétermination"), ("codécision", r"codécision"), ("participation", r"participation"), ("consultation", r"consultation")]}),
    "Eigenverantwortung": ("de", r"eigenverantwort|selbstverantwort", {
        "en": [("ownership", r"ownership"), ("own responsibility", r"own responsibilit|responsibility of their own"), ("personal / individual responsibility", r"(personal|individual) responsibilit"),
               ("self-reliance", r"self-relian"), ("responsibility (other)", r"responsib")],
        "fr": [("appropriation", r"appropriation"), ("resp. propre / personnelle", r"responsabilités? (propre|personnelle|individuelle)|propre responsabilité"),
               ("responsabilisation", r"responsabilis"), ("responsabilité (autre)", r"responsab")]}),
    "Entscheidungsgewalt": ("de", r"entscheidungsgewalt", {
        "en": [("decision-making power", r"decision-making power"), ("power to decide", r"power(s)? (of decision|to decide)"), ("authority", r"authorit"),
               ("power", r"\bpowers?\b"), ("decision(s)", r"decision")],
        "fr": [("pouvoir de décision / décisionnel", r"pouvoirs? (de décision|décisionn)"), ("pouvoir", r"pouvoir"), ("décision", r"décision"), ("compétence", r"compétence")]}),
}
LANG_IDX = {"en": 0, "de": 1, "fr": 2}


def entropy(shares):
    return -sum(p * math.log2(p) for p in shares if p > 0)


def main():
    rows = [l.rstrip("\n").split("\t") for l in gzip.open(ROOT / "data/raw/europarl/triples_hits.tsv.gz", "rt", encoding="utf-8")]
    out, ent, ex = [], [], []
    for src, (sl, srx, targets) in SPEC.items():
        sub = [r for r in rows if re.search(srx, r[LANG_IDX[sl]], re.I)]
        for tl, cats in targets.items():
            counts = {lab: 0 for lab, _ in cats}
            counts["other / paraphrase"] = 0
            for r in sub:
                t = r[LANG_IDX[tl]]
                lab = next((lab for lab, rx in cats if re.search(rx, t, re.I)), "other / paraphrase")
                counts[lab] += 1
                if len(ex) < 4000:
                    ex.append(dict(source_term=src, target_lang=tl, rendering=lab, en=r[0], de=r[1], fr=r[2]))
            n = len(sub)
            sh = {k: v / n for k, v in counts.items()} if n else {}
            for k, v in counts.items():
                out.append(dict(source="europarl", source_lang=sl, source_term=src, target_lang=tl, rendering=k, count=v, n=n, share=v / n if n else None))
            H = entropy(sh.values())
            top = max(((k, v) for k, v in sh.items() if k != "other / paraphrase"), key=lambda x: x[1])
            ent.append(dict(source_lang=sl, source_term=src, target_lang=tl, n=n, entropy_bits=round(H, 3), effective_renderings=round(2 ** H, 2),
                            top_rendering=top[0], top_share=round(top[1], 3), other_share=round(sh["other / paraphrase"], 3)))
    # 'agency' in the capacity sense: EN 'agency' whose DE/FR side shows no organisation word
    ag = [r for r in rows if re.search(r"\bagenc(y|ies)\b", r[0], re.I)]
    cap = [r for r in ag if re.search(r"\b(human|individual|personal|moral|political|own) agency\b|\bagency of (the )?(people|citizens|women|individuals)\b", r[0], re.I)]
    org = [r for r in ag if ORG.search(r[1]) or ORG.search(r[2]) or re.search(r"\bAgency\b|agency work|agency workers|agency staff|the agency\b|an agency\b|this agency\b", r[0])]
    ent.append(dict(source_lang="en", source_term="agency (all)", target_lang="-", n=len(ag), entropy_bits=None, effective_renderings=None,
                    top_rendering=f"organisation sense ≥{len(org)} ({len(org)/len(ag):.1%}); capacity-sense patterns: {len(cap)}", top_share=None, other_share=None))
    pd.DataFrame(out).to_csv(ROOT / "data/clean/europarl_renderings.csv", index=False)
    pd.DataFrame(ent).to_csv(ROOT / "data/clean/europarl_entropy.csv", index=False)
    pd.DataFrame(ex).to_csv(ROOT / "data/clean/europarl_examples.csv", index=False)
    print(pd.DataFrame(ent).to_string())
    for r in cap[:10]:
        print("CAP:", r[0][:200])


# Italian renderings for the English sources (Europarl EN–IT joined on the identical English sentence → quads)
IT = {
    "self-determination": [("autodeterminazione", r"autodetermin"), ("disporre di sé", r"disporre di s"), ("autonomia", r"autonom"), ("indipendenza", r"indipenden")],
    "autonomy": [("autonomia", r"autonom"), ("indipendenza", r"indipenden"), ("autodeterminazione", r"autodetermin"), ("margine di manovra", r"margine")],
    "sovereignty": [("sovranità", r"sovran"), ("indipendenza", r"indipenden"), ("autonomia", r"autonom")],
    "empowerment / empower": [("empowerment (loan)", r"empowerment"), ("emancipazione", r"emancip"), ("responsabilizzazione", r"responsabilizz"),
                              ("rafforzamento / potenziamento", r"rafforz|potenzi"), ("conferire / dare potere", r"conferi|dare (più )?pot|\bpoter[ei]\b"),
                              ("capacità", r"capacit"), ("partecipazione", r"partecipazion"), ("autonomia", r"autonom")],
    "freedom of choice": [("libertà di scelta / libera scelta", r"libertà di scelt|libera scelta"), ("scegliere liberamente", r"scegliere liberamente|liberamente scelt"), ("libertà", r"libertà")],
    "co-determination": [("codecisione", r"codecision"), ("cogestione", r"cogestion"), ("codeterminazione", r"codetermin"), ("partecipazione", r"partecipazion"), ("consultazione", r"consultazion")],
    "decision-making power": [("potere decisionale", r"poter\w* decisional|potere di decision"), ("competenze", r"competenz"), ("poteri", r"\bpoter[ei]\b")],
    "capacity to act": [("capacità d'azione", r"capacità d.azione|capacità di azione"), ("capacità di agire", r"capacità d.agire|capac\w* di agire|capace di agire"),
                        ("capacità d'intervento / intervenire", r"capacità d.intervento|intervenire"), ("agire", r"\bagire\b")],
    "emancipation": [("emancipazione", r"emancip"), ("liberazione", r"liberazion"), ("parità", r"parità")],
}


def main_en4():
    """English sources → DE, FR, IT on the same sentence set (quads), for the English-first translation fan."""
    rows = [l.rstrip("\n").split("\t") for l in gzip.open(ROOT / "data/raw/europarl/quads_hits.tsv.gz", "rt", encoding="utf-8")]
    out, ent = [], []
    for src, (sl, srx, targets) in SPEC.items():
        if sl != "en":
            continue
        sub = [r for r in rows if re.search(srx, r[0], re.I)]
        for tl, cats, col in (("de", targets["de"], 1), ("fr", targets["fr"], 2), ("it", IT[src], 3)):
            counts = {lab: 0 for lab, _ in cats}
            counts["other / paraphrase"] = 0
            for r in sub:
                counts[next((lab for lab, rx in cats if re.search(rx, r[col], re.I)), "other / paraphrase")] += 1
            n = len(sub)
            for k, v in counts.items():
                out.append(dict(source_term=src, target_lang=tl, rendering=k, count=v, n=n, share=v / n))
            sh = [v / n for v in counts.values()]
            top = max(((k, v) for k, v in counts.items() if k != "other / paraphrase"), key=lambda x: x[1])
            ent.append(dict(source_term=src, target_lang=tl, n=n, effective_renderings=round(2 ** entropy(sh), 2),
                            top_rendering=top[0], top_share=round(top[1] / n, 3), other_share=round(counts["other / paraphrase"] / n, 3)))
    pd.DataFrame(out).to_csv(ROOT / "data/clean/europarl_renderings_en4.csv", index=False)
    pd.DataFrame(ent).to_csv(ROOT / "data/clean/europarl_entropy_en4.csv", index=False)
    print(pd.DataFrame(ent).to_string())


if __name__ == "__main__":
    main()
    main_en4()
