"""Single registry of tracked terms (SPEC §2 ladder, §4 term list).

Each entry: (lang, label, [surface variants], rung, family)
  rung   : 1 capacity · 2 choice · 3 maturity · 4 self-government · 5 co-decision
           · 6 power-to-decide · 7 sovereignty · None (not a ladder term)
  family : 'agent' (machine sense), 'sovereign_tech', 'trait', 'baseline', 'ladder'
Variants are exact phrases; German/French inflections are listed explicitly because
exact-phrase search does not stem.
"""
RUNGS = {1: "Can I act? (capacity)", 2: "Am I free to choose?", 3: "Am I mature enough? (Mündigkeit)",
         4: "Do I govern myself?", 5: "Do we decide together?", 6: "Who holds the power to decide?",
         7: "Who is the final authority? (sovereignty)"}
RUNG_SHORT = {1: "capacity", 2: "choice", 3: "maturity", 4: "self-government", 5: "co-decision",
              6: "power to decide", 7: "sovereignty"}

T = [
    # ---------------- English ----------------
    ("en", "agentic", ["agentic"], None, "agent"),
    ("en", "AI agent(s)", ["AI agent", "AI agents"], None, "agent"),
    ("en", "agentic AI", ["agentic AI"], None, "agent"),
    ("en", "high agency", ["high agency", "high-agency"], None, "trait"),
    ("en", "low agency", ["low agency", "low-agency"], None, "trait"),
    ("en", "human agency", ["human agency"], None, "trait"),
    ("en", "sovereign AI", ["sovereign AI"], None, "sovereign_tech"),
    ("en", "sovereign cloud", ["sovereign cloud"], None, "sovereign_tech"),
    ("en", "sovereign compute", ["sovereign compute"], None, "sovereign_tech"),
    ("en", "digital sovereignty", ["digital sovereignty"], None, "sovereign_tech"),
    ("en", "tech sovereignty", ["tech sovereignty", "technological sovereignty", "technology sovereignty"], None, "sovereign_tech"),
    ("en", "data sovereignty", ["data sovereignty"], None, "sovereign_tech"),
    ("en", "strategic autonomy", ["strategic autonomy"], None, "sovereign_tech"),
    ("en", "sovereign debt", ["sovereign debt"], None, "baseline"),
    ("en", "sovereign wealth fund", ["sovereign wealth fund", "sovereign wealth funds"], None, "baseline"),
    # ladder
    ("en", "agency", ["agency"], 1, "ladder"),
    ("en", "freedom of choice", ["freedom of choice"], 2, "ladder"),
    ("en", "emancipation", ["emancipation"], 3, "ladder"),
    ("en", "self-determination", ["self-determination", "self determination"], 4, "ladder"),
    ("en", "autonomy", ["autonomy"], 4, "ladder"),
    ("en", "empowerment", ["empowerment"], 1, "ladder"),
    ("en", "co-determination", ["co-determination", "codetermination"], 5, "ladder"),
    ("en", "decision-making power", ["decision-making power", "decision-making authority"], 6, "ladder"),
    ("en", "sovereignty", ["sovereignty"], 7, "ladder"),
    # ---------------- German ----------------
    ("de", "agentisch", ["agentisch", "agentische", "agentischen", "agentischer", "agentisches"], None, "agent"),
    ("de", "KI-Agent(en)", ["KI-Agent", "KI-Agenten"], None, "agent"),
    ("de", "agentische KI", ["agentische KI", "agentischen KI", "agentischer KI"], None, "agent"),
    ("de", "agentic (loan)", ["agentic"], None, "agent_loan"),
    ("de", "AI agent (loan)", ["AI agent", "AI agents", "AI-Agent", "AI-Agenten"], None, "agent_loan"),
    ("de", "High Agency (loan)", ["high agency", "high-agency"], None, "trait"),
    ("de", "souveräne KI", ["souveräne KI", "souveränen KI", "souveräner KI"], None, "sovereign_tech"),
    ("de", "souveräne Cloud", ["souveräne Cloud", "souveränen Cloud", "souveräner Cloud"], None, "sovereign_tech"),
    ("de", "digitale Souveränität", ["digitale Souveränität", "digitalen Souveränität", "digitaler Souveränität"], None, "sovereign_tech"),
    ("de", "technologische Souveränität", ["technologische Souveränität", "technologischen Souveränität", "technologischer Souveränität"], None, "sovereign_tech"),
    ("de", "Datensouveränität", ["Datensouveränität"], None, "sovereign_tech"),
    ("de", "strategische Autonomie", ["strategische Autonomie", "strategischen Autonomie"], None, "sovereign_tech"),
    ("de", "sovereign AI (loan)", ["sovereign AI", "Sovereign Cloud"], None, "sovereign_loan"),
    # ladder
    ("de", "Handlungsfähigkeit", ["Handlungsfähigkeit"], 1, "ladder"),
    ("de", "Handlungsmacht", ["Handlungsmacht"], 1, "ladder"),
    ("de", "Entscheidungsfreiheit", ["Entscheidungsfreiheit"], 2, "ladder"),
    ("de", "Mündigkeit", ["Mündigkeit"], 3, "ladder"),
    ("de", "Selbstbestimmung", ["Selbstbestimmung"], 4, "ladder"),
    ("de", "informationelle Selbstbestimmung", ["informationelle Selbstbestimmung", "informationellen Selbstbestimmung"], 4, "ladder_sub"),
    ("de", "Autonomie", ["Autonomie"], 4, "ladder"),
    ("de", "Mitbestimmung", ["Mitbestimmung"], 5, "ladder"),
    ("de", "Entscheidungsgewalt", ["Entscheidungsgewalt", "Entscheidungsbefugnis"], 6, "ladder"),
    ("de", "Souveränität", ["Souveränität"], 7, "ladder"),
    ("de", "Eigenverantwortung", ["Eigenverantwortung", "Selbstverantwortung"], None, "ladder_extra"),
    # ---------------- French ----------------
    ("fr", "agentique", ["agentique", "agentiques"], None, "agent"),
    ("fr", "agent(s) IA", ["agent IA", "agents IA", "agent d'IA", "agents d'IA"], None, "agent"),
    ("fr", "IA agentique", ["IA agentique"], None, "agent"),
    ("fr", "agentic (loan)", ["agentic"], None, "agent_loan"),
    ("fr", "AI agent (loan)", ["AI agent", "AI agents"], None, "agent_loan"),
    ("fr", "high agency (loan)", ["high agency", "high-agency"], None, "trait"),
    ("fr", "IA souveraine", ["IA souveraine", "IA souveraines"], None, "sovereign_tech"),
    ("fr", "cloud souverain", ["cloud souverain", "clouds souverains"], None, "sovereign_tech"),
    ("fr", "souveraineté numérique", ["souveraineté numérique"], None, "sovereign_tech"),
    ("fr", "souveraineté technologique", ["souveraineté technologique"], None, "sovereign_tech"),
    ("fr", "souveraineté des données", ["souveraineté des données"], None, "sovereign_tech"),
    ("fr", "autonomie stratégique", ["autonomie stratégique"], None, "sovereign_tech"),
    ("fr", "sovereign AI (loan)", ["sovereign AI"], None, "sovereign_loan"),
    ("fr", "dette souveraine", ["dette souveraine", "dettes souveraines"], None, "baseline"),
    ("fr", "fonds souverain", ["fonds souverain", "fonds souverains"], None, "baseline"),
    # ladder
    ("fr", "agentivité", ["agentivité"], 1, "ladder"),
    ("fr", "capacité d'agir", ["capacité d'agir"], 1, "ladder"),
    ("fr", "pouvoir d'agir", ["pouvoir d'agir"], 1, "ladder"),
    ("fr", "liberté de choix", ["liberté de choix"], 2, "ladder"),
    ("fr", "libre arbitre", ["libre arbitre"], 2, "ladder"),
    ("fr", "émancipation", ["émancipation"], 3, "ladder"),
    ("fr", "autodétermination", ["autodétermination"], 4, "ladder"),
    ("fr", "autonomie", ["autonomie"], 4, "ladder"),
    ("fr", "cogestion", ["cogestion"], 5, "ladder"),
    ("fr", "autogestion", ["autogestion"], 5, "ladder"),
    ("fr", "pouvoir de décision", ["pouvoir de décision", "pouvoir décisionnel"], 6, "ladder"),
    ("fr", "souveraineté", ["souveraineté"], 7, "ladder"),
]

TERMS = [dict(lang=l, term=t, variants=v, rung=r, family=f) for l, t, v, r, f in T]


def by(lang=None, family=None):
    return [x for x in TERMS if (lang is None or x["lang"] == lang) and (family is None or x["family"] == family)]
