"""Why did computer science say 'agentic'? Cue words in sentences using 'agentic', AI sense vs psychology sense (English papers).
Tests the hunch that the AI sense kept 'acts on its own' (autonomy, goals, decisions) but dropped 'acts for someone'.
Input: data/clean/drift_sentences.csv.gz (OpenAlex sentences, rule-labelled senses). Output: data/clean/why_agentic_cues.csv,
data/clean/why_agentic_definitions.csv (sentences in which papers define the term)."""
import re
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]; C = ROOT / "data" / "clean"
CUES = {
    "acts on its own (autonomy, independently, without humans)": r"\bautonom\w*|\bindependent(?:ly)?\b|\bon (?:its|their) own\b|\bwithout (?:human|direct|continuous|constant)\b|\bself-direct\w*",
    "goals and plans": r"\bgoals?\b|\bgoal-(?:directed|oriented)\b|\bplan(?:s|ning)?\b|\bmulti-step\b",
    "decides and chooses": r"\bdecid\w*|\bdecision\w*|\bchoice\w*|\bchoos\w*|\bjudg(?:e|ment)\w*",
    "takes actions, uses tools": r"\bactions?\b|\bexecut\w*|\btools?\b|\btool-use\b|\binteract\w* with (?:the )?(?:environment|tools)",
    "will, intention, self (psychology core)": r"\bintention\w*|\bintend\w*|\bwill(?:power)?\b(?! be)|\bvolition\w*|\bself-(?:efficacy|regulat\w*|determin\w*)|\bsense of (?:self|agency)\b|\bempower\w*",
    "acts for someone (on behalf of, user's, principal, delegate)": r"\bon (?:behalf|the behalf) of\b|\bon (?:a|the) user'?s? behalf\b|\bprincipals?\b|\bdelegat\w*|\bfor (?:the )?(?:user|users|humans|people|clients|customers)\b",
    "human control (oversight, in the loop)": r"\bhuman[- ]in[- ]the[- ]loop\b|\boversight\b|\bsupervis\w*|\bhuman control\b",
}
DEF = r"\bagentic\b[^.]{0,40}\b(?:refers? to|is defined as|denotes|means|describes?|are systems that|systems? that can|which can)\b|\bby ['\"‘“]?agentic['\"’”]?,? we mean\b|\bwe define\b[^.]{0,40}\bagentic\b"


def main():
    d = pd.read_csv(C / "drift_sentences.csv.gz")
    d = d[(d.lang == "en") & d.kind.isin(["adj_q", "adj_y", "adj_qy"])].drop_duplicates("sentence")
    d["group"] = None
    d.loc[(d.sense == "AI / computing") & (d.year >= 2023), "group"] = "AI sense, 2023–2026"
    d.loc[(d.sense == "psychology / social science"), "group"] = "psychology sense, all years"
    d = d[d.group.notna()]
    rows = []
    for g, x in d.groupby("group"):
        low = x.sentence.str.lower()
        for k, rx in CUES.items():
            rows.append({"group": g, "cue": k, "n": len(x), "hits": int(low.str.contains(rx, regex=True).sum()),
                         "share": round(low.str.contains(rx, regex=True).mean(), 4)})
    out = pd.DataFrame(rows); out.to_csv(C / "why_agentic_cues.csv", index=False)
    print(out.pivot(index="cue", columns="group", values="share").round(3).to_string())
    print(out.groupby("group").n.first().to_string())
    defs = d[d.sentence.str.contains(DEF, case=False, regex=True)][["year", "group", "sentence"]]
    defs.to_csv(C / "why_agentic_definitions.csv", index=False)
    print(len(defs), "definition sentences")


if __name__ == "__main__":
    main()
