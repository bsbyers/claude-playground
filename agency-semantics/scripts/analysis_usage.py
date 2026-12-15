"""Usage / implication coding of the usage corpus (beyond frequency).
Sovereignty sentences → holder (whose?), counterpart (against whom?), object (over what?), mode (goal / product / critique).
Agent sentences      → principal (on whose behalf?), control framing (autonomy / delegation / oversight / replacement / assistance / risk).
Rules: multilingual dictionaries. Holder and principal take an explicit possessive pattern first, else the keyword nearest the
term (≤ 160 characters), else 'unspecified'. Framing and counterpart are multi-label (share of sentences mentioning each).
Hand audits: data/clean/sense_samples/usage_audit_*.csv. Output: data/clean/usage_coded.csv, usage_summary_*.csv
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))  # allow `python -I` runs

import pandas as pd

from analysis_senses import label as sense_label
from build_usage_corpus import RXC

C = Path(__file__).parents[1] / "data/clean"


def rx(*alts):
    return re.compile(r"(?<![\w-])(?:" + "|".join(alts) + r")(?![\w-])", re.I)


HOLDER = {
    "state / nation": rx(r"nation(?:s|al|ale|aux|alen|ale[nrs]?)?", r"countr(?:y|ies)", r"governments?", r"states?(?! of the art)", r"sovereign nations?",
                         r"swiss", r"switzerland", r"germany", r"german", r"france", r"french", r"america(?:n|ns)?", r"u\.?s\.?", r"china", r"chinese", r"india(?:n)?",
                         r"canada", r"japan", r"korea", r"uk", r"britain", r"public sector", r"public administration", r"federal",
                         r"staat(?:es|en|lich\w*)?", r"bund(?:es\w*)?", r"bundesrat\w*", r"kanton\w*", r"parlament\w*", r"conseil fédéral", r"cantons?", r"cantona\w*", r"sénat", r"assemblée nationale",
                         r"senate", r"congress", r"ministr\w+", r"minist[eè]re\w*", r"swiss government cloud", r"schweiz\w*", r"deutschland\w*", r"länder", r"regierung\w*", r"verwaltung\w*", r"öffentliche[nr]? (?:hand|verwaltung|sektor)", r"kommune\w*", r"behörde\w*",
                         r"état(?:s)?", r"pays", r"suisse", r"gouvernement\w*", r"administrations?", r"collectivités?", r"secteur public", r"confédération"),
    "Europe / EU": rx(r"europe(?:an|ans)?", r"eu", r"european union", r"europa", r"europäisch\w*", r"européen(?:ne|nes|s)?", r"ue", r"union européenne"),
    "organisation / customer": rx(r"compan(?:y|ies)", r"enterprises?", r"business(?:es)?", r"organi[sz]ations?", r"customers?", r"clients?", r"firms?", r"vendors?",
                                  r"institutions?", r"universit(?:y|ies)", r"hospitals?", r"banks?", r"providers?", r"your", r"you",
                                  r"unternehmen\w*", r"firmen", r"organisation(?:en)?", r"kunden", r"hochschule\w*", r"institution(?:en)?", r"mittelstand\w*", r"kmu", r"bibliothek\w*", r"schulen",
                                  r"entreprises?", r"organisations?", r"établissements?", r"pme", r"clients?"),
    "individual / citizen": rx(r"users?", r"individuals?", r"citizens?", r"people", r"persons?", r"personal", r"consumers?", r"patients?", r"students?", r"learners?", r"teachers?", r"humans?",
                               r"bürger\w*", r"nutzer\w*", r"nutzende\w*", r"menschen", r"einzelne\w*", r"verbraucher\w*", r"patient\w*", r"lernende\w*", r"schüler\w*", r"lehrkräfte\w*", r"persönlich\w*", r"individuell\w*",
                               r"citoyen\w*", r"utilisateur\w*", r"individus?", r"individuel\w*", r"personnes?", r"usagers?", r"consommateurs?", r"élèves?", r"enseignants?"),
    "community / Indigenous": rx(r"indigenous", r"tribal", r"tribes?", r"native", r"first nations", r"māori", r"maori", r"communit(?:y|ies)", r"aboriginal",
                                 r"indigen\w*", r"gemeinschaft\w*", r"autochtones?", r"communautés?", r"peuples? autochtones?"),
}
COUNTER = {
    "US / Big Tech": rx(r"u\.?s\.?(?: tech| cloud| companies| providers| hyperscalers)?", r"americ\w+", r"us-\w+", r"usa", r"big tech", r"hyperscalers?", r"gafam?", r"microsoft", r"google",
                        r"amazon", r"aws", r"azure", r"meta", r"openai", r"nvidia", r"silicon valley", r"cloud act", r"tech giants?", r"géants? du numérique", r"us-konzern\w*",
                        r"amerikanisch\w*", r"usa", r"américain\w*", r"états-unis", r"tech-konzern\w*", r"plattformkonzern\w*"),
    "China": rx(r"china", r"chinese", r"huawei", r"chines\w*", r"chine", r"chinois\w*"),
    "dependence (generic)": rx(r"dependen\w+", r"reliance", r"lock-?in", r"vendor lock", r"abhängig\w*", r"dépendan\w+", r"verwundbar\w*", r"vulnerab\w*"),
}
OBJECT = {
    "data": rx(r"data", r"daten\w*", r"données"),
    "infrastructure / cloud / compute": rx(r"infrastructures?", r"cloud\w*", r"compute", r"computing", r"chips?", r"semiconductors?", r"data ?cent(?:er|re)s?", r"gpus?",
                                           r"infrastruktur\w*", r"rechenzentr\w*", r"rechen\w*", r"halbleiter\w*", r"centres? de données", r"calcul"),
    "AI / models": rx(r"ai", r"a\.i\.", r"models?", r"llms?", r"artificial intelligence", r"ki", r"künstliche\w* intelligenz", r"modelle?", r"ia", r"intelligence artificielle", r"modèles?"),
    "software / open source": rx(r"software", r"open[- ]source", r"operating systems?", r"platforms?", r"apps?", r"logiciels?", r"plattform\w*", r"plateformes?", r"quelloffen\w*"),
    "security / defence": rx(r"security", r"cyber\w*", r"defen[cs]e", r"military", r"sicherheit\w*", r"verteidigung\w*", r"sécurité", r"défense", r"militaire\w*"),
}
MODE = {
    "critique / scepticism": rx(r"washing", r"illusion\w*", r"myths?", r"buzzwords?", r"so-called", r"hype\w*", r"marketing", r"nonsense", r"theater", r"theatre", r"fig leaf", r"lip service",
                                r"schlagwort\w*", r"sogenannte\w*", r"modewort", r"leerformel", r"prétendue?", r"soi-disant", r"mirage", r"fumisterie", r"slogan"),
    "product / offer": rx(r"offers?", r"offering", r"launch\w*", r"products?", r"customers?", r"pricing", r"sells?", r"selling", r"vendors?", r"service[- ]level", r"sla",
                          r"we (?:offer|provide|build|deliver)", r"marketed", r"go-to-market", r"startups?", r"anbieter\w*", r"produkt\w*", r"verkauf\w*", r"kunden",
                          r"offre commerciale", r"produits?", r"vend\w+", r"commercial\w*", r"fournisseurs?"),
    "goal / aspiration": rx(r"must", r"need(?:s|ed)? to", r"should", r"strengthen\w*", r"achiev\w+", r"secur(?:e|ing) (?:our|its|their)", r"regain\w*", r"protect\w*", r"strategy", r"strategic",
                            r"stärk\w+", r"sichern", r"erlangen", r"gewährleist\w+", r"müssen", r"sollte\w*", r"ziel\w*", r"strategie\w*",
                            r"renforc\w+", r"garantir", r"préserver", r"reconquérir", r"doit", r"doivent", r"stratégi\w+", r"objectif\w*", r"enjeu\w*"),
}
PRINCIPAL = {
    "user / individual": rx(r"users?", r"you", r"your", r"people", r"individuals?", r"consumers?", r"humans?", r"persons?", r"patients?", r"students?", r"citizens?",
                            r"nutzer\w*", r"menschen", r"bürger\w*", r"lernende\w*", r"utilisateur\w*", r"personnes?", r"citoyens?", r"usagers?", r"humains?"),
    "organisation / employer": rx(r"enterprises?", r"compan(?:y|ies)", r"business(?:es)?", r"organi[sz]ations?", r"firms?", r"teams?", r"employers?", r"customers?", r"workforce", r"industr(?:y|ies)",
                                  r"unternehmen\w*", r"firmen", r"organisation\w*", r"betrieb\w*", r"industrie\w*", r"kunden", r"entreprises?", r"organisations?", r"industri\w*", r"clients?"),
    "developer / engineer": rx(r"developers?", r"engineers?", r"programmers?", r"coders?", r"devs?", r"software engineering", r"entwickler\w*", r"développeur\w*", r"ingénieur\w*"),
    "state / public sector": rx(r"governments?", r"agenc(?:y|ies)", r"public sector", r"federal", r"military", r"defen[cs]e", r"regulators?", r"verwaltung\w*", r"behörde\w*", r"staat\w*",
                                r"öffentliche\w*", r"administration\w*", r"secteur public", r"état", r"gouvernement\w*"),
}
FRAME = {
    "autonomy": rx(r"autonomous(?:ly)?", r"autonomy", r"independently", r"on (?:its|their) own", r"without (?:human|any human|people)", r"self-directed", r"proactive\w*", r"unsupervised",
                   r"autonom\w*", r"selbst(?:st)?ändig\w*", r"eigenständig\w*", r"ohne menschlich\w*", r"autonome\w*", r"de manière autonome", r"sans (?:intervention )?humaine?"),
    "delegation (acts for someone)": rx(r"on (?:behalf|your behalf) of", r"on behalf", r"for you", r"delegat\w+", r"in your name", r"acts? for", r"im auftrag", r"stellvertretend", r"für sie", r"delegier\w+",
                                        r"pour le compte", r"à (?:votre|leur) place", r"délégu\w+", r"en votre nom"),
    "oversight / control": rx(r"human[- ]in[- ]the[- ]loop", r"oversight", r"supervis\w+", r"control\w*", r"governance", r"guardrails?", r"accountab\w+", r"approv\w+", r"audit\w*", r"permissions?",
                              r"kontroll\w*", r"aufsicht\w*", r"steuer(?:ung|n|bar)\w*", r"governance", r"überwach\w*", r"contrôl\w*", r"gouvernance", r"humain dans la boucle", r"encadr\w+"),
    "replacement (instead of people)": rx(r"replac\w+", r"instead of (?:humans?|people|workers?|employees|staff)", r"(?<!bad )(?<!good )(?<!great )jobs?(?! of)", r"workforce", r"workers?", r"employees?", r"headcount", r"labou?r market",
                                          r"layoffs?", r"ersetz\w+", r"arbeitsplätze?", r"fachkräfte\w*", r"arbeitskräfte\w*", r"stellen", r"remplac\w+", r"emplois?", r"main-d.œuvre", r"salariés?", r"travailleurs?"),
    "assistance / collaboration": rx(r"assist\w*", r"help\w*", r"support\w*", r"copilots?", r"collaborat\w+", r"augment\w*", r"team ?mates?", r"partners?", r"unterstütz\w+", r"assistent\w*",
                                     r"zusammenarbeit\w*", r"hilf\w*", r"assist\w*", r"aid\w*", r"accompagn\w+", r"collabor\w+", r"soutien"),
    "risk / security": rx(r"risks?", r"security", r"attacks?", r"threats?", r"malicious", r"vulnerab\w+", r"safety", r"misuse", r"harms?", r"dangerous", r"exploit\w*",
                          r"risik\w*", r"sicherheit\w*", r"angriff\w*", r"gefahr\w*", r"missbrauch\w*", r"risques?", r"sécurité", r"attaques?", r"menaces?", r"dangers?"),
}
POSS = {  # explicit holder patterns: "X's sovereignty", "sovereignty of X", "European digital sovereignty", "Souveränität Europas", "souveraineté européenne"
    "community / Indigenous": re.compile(r"indigenous|tribal|tribes?\b|first nations|autochton|indigen", re.I),
    "Europe / EU": re.compile(r"europas\s+(?:\w+\s+)?souver|europe(?:'s|an)\s+(?:\w+\s+){0,2}(?:sovereign|souver)|sovereignty of (?:the )?(?:eu|europe)|souveränität (?:europas|der eu)|europäische[nr]? (?:digitale[nr]? )?souver|"
                              r"souveraineté (?:\w+ ){0,2}(?:européenne|de l.europe|de l.ue)", re.I),
    "state / nation": re.compile(r"national\s+(?:\w+\s+)?sovereign|sovereignty of (?:the )?(?:state|nation|countr)|(?:country|nation|state)(?:'s|s') (?:\w+ )?sovereign|nationale[nr]? (?:digitale[nr]? )?souver|"
                                 r"souveränität (?:der schweiz|des staates|deutschlands|des bundes)|souveraineté (?:\w+ ){0,2}(?:nationale|de la france|de la suisse|de l.état)", re.I),
    "individual / citizen": re.compile(r"(?:user|individual|citizen|personal|consumer)s?(?:'s|') (?:\w+ )?sovereign|souveränität (?:der|von) (?:bürger|nutzer|menschen|einzelnen)|souveraineté (?:\w+ ){0,2}(?:des citoyens|des utilisateurs|individuelle)", re.I),
    "individual / citizen (self-sovereign)": re.compile(r"self-sovereign", re.I),
}


def nearest(sentence, term_span, cats, maxdist=160):
    best, bd = None, 10 ** 9
    for lab, r in cats.items():
        for m in r.finditer(sentence):
            d = 0 if m.start() <= term_span[0] <= m.end() else min(abs(m.start() - term_span[1]), abs(term_span[0] - m.end()))
            if d < bd:
                best, bd = lab, d
    return best if bd <= maxdist else "unspecified"


def multi(sentence, cats):
    return [lab for lab, r in cats.items() if r.search(sentence)]


def code_row(r):
    s = r.sentence
    m = RXC[(r.family, r.lang)].search(s)
    span = m.span() if m else (0, 0)
    term = m.group(0) if m else ""
    # mask the matched term itself so 'sovereign AI' does not code its own 'AI' as object, etc.
    masked = s[:span[0]] + " " * (span[1] - span[0]) + s[span[1]:]
    out = {"term": term}
    if r.family == "sov":
        hold = next((lab.split(" (")[0] for lab, p in POSS.items() if p.search(s)), None)
        out["holder"] = hold or nearest(masked, span, HOLDER)
        out["counterpart"] = "|".join(multi(r.context, COUNTER)) or "none"
        obj = multi(masked, OBJECT)
        if re.search(r"data|daten|données", term, re.I):
            obj = ["data"] + [o for o in obj if o != "data"]
        elif re.search(r"cloud|compute|infrastr|rechen|calcul", term, re.I):
            obj = ["infrastructure / cloud / compute"] + [o for o in obj if not o.startswith("infra")]
        elif re.search(r"\bai\b|\bki\b|\bia\b|model|llm", term, re.I):
            obj = ["AI / models"] + [o for o in obj if o != "AI / models"]
        out["object"] = "|".join(obj) or "unspecified"
        mode = multi(r.context, MODE)
        out["mode"] = ("critique / scepticism" if "critique / scepticism" in mode else "product / offer" if "product / offer" in mode
                       else "goal / aspiration" if "goal / aspiration" in mode else "descriptive / other")
    else:
        out["principal"] = nearest(masked, span, PRINCIPAL)
        out["framing"] = "|".join(multi(masked, FRAME)) or "technical / descriptive only"
    return pd.Series(out)


def summarise(df):
    sov, ag = df[df.family == "sov"], df[df.family == "agent"]
    g = ["source", "lang"]
    hs = sov.groupby(g).holder.value_counts(normalize=True).rename("share").reset_index()
    hs["n"] = hs.groupby(g)["share"].transform("size")
    hs = hs.merge(sov.groupby(g).size().rename("n_sentences").reset_index(), on=g)
    hs.to_csv(C / "usage_summary_sov_holder.csv", index=False)
    rows = []
    for (src, lang), x in sov.groupby(g):
        for col, cats in (("counterpart", list(COUNTER) + ["none"]), ("object", list(OBJECT)), ("mode", ["goal / aspiration", "product / offer", "critique / scepticism", "descriptive / other"])):
            for c in cats:
                rows.append(dict(source=src, lang=lang, dim=col, code=c, share=x[col].str.split("|").apply(lambda v: c in v).mean(), n=len(x)))
    pd.DataFrame(rows).to_csv(C / "usage_summary_sov_other.csv", index=False)
    rows = []
    for (src, lang), x in ag.groupby(g):
        for c in list(FRAME) + ["technical / descriptive only"]:
            rows.append(dict(source=src, lang=lang, dim="framing", code=c, share=x.framing.str.split("|").apply(lambda v: c in v).mean(), n=len(x)))
        for c in list(PRINCIPAL) + ["unspecified"]:
            rows.append(dict(source=src, lang=lang, dim="principal", code=c, share=(x.principal == c).mean(), n=len(x)))
    pd.DataFrame(rows).to_csv(C / "usage_summary_agent.csv", index=False)


def main():
    df = pd.read_csv(C / "usage_sentences.csv")
    # bare 'agentic / agentique / agentisch' is often the psychology sense (people being agentic): keep AI-sense agent sentences only
    bare = df.sentence.str.contains(r"agenti(?:c|que|sch)", case=False) & ~df.sentence.str.contains(r"\bai\b|\bki\b|\bia\b|llm|agents?\b|agenten|model|system", case=False)
    psych = df.apply(lambda r: r.family == "agent" and sense_label(r.context) == "psychology / social science", axis=1)
    n0 = len(df)
    df = df[~((df.family == "agent") & (bare | psych))]
    print(f"dropped {n0 - len(df)} non-AI 'agentic' sentences (psychology sense)")
    coded = df.join(df.apply(code_row, axis=1))
    coded.to_csv(C / "usage_coded.csv", index=False)
    summarise(coded)
    sov = coded[coded.family == "sov"]
    print((pd.crosstab([sov.source, sov.lang], sov.holder, normalize="index") * 100).round(0).to_string())
    ag = coded[coded.family == "agent"]
    print((pd.crosstab([ag.source, ag.lang], ag.principal, normalize="index") * 100).round(0).to_string())
    s = pd.read_csv(C / "usage_summary_agent.csv")
    print((s[s.dim == "framing"].pivot_table(index=["source", "lang"], columns="code", values="share") * 100).round(0).to_string())
    o = pd.read_csv(C / "usage_summary_sov_other.csv")
    print((o.pivot_table(index=["source", "lang"], columns=["dim", "code"], values="share") * 100).round(0).T.to_string())


if __name__ == "__main__":
    main()
