---
title: From relay to handshake (outline)
subtitle: AI-to-AI scope exchange between GCs and subs
date: '2026-11-30'
source: claude-playground
original_url: null
branch: claude/wonderful-volta-ihh9bl
repo_path: belidor-post/outline.md
tags:
- construction
- ai-agents
- preconstruction
- productivity
- guest-post
summary: Outline for a guest post on how AI agents could change the scope handoff between general contractors and subcontractors.
note: Planned as a LinkedIn guest post for Belidor; title options include "Scope as a handshake".
author: Brandon S. Byers, D.Sc.
status: draft
license: © Brandon S. Byers. All rights reserved.
word_count: 1161
---

# Outline

Each paragraph follows PEEL. Point, Evidence, Explain, Link. Bullets only. Figures trace to `stats.csv`. Notes for Branno are in italics.

## Shape and word budget

| Part | Paragraphs | Words |
|---|---|---|
| Hook | 1 | 80 |
| Main argument | 5 | 520 |
| Objections | 3 | 240 |
| The record | 1 | 80 |
| Outlook and close | 1 | 100 |
| Total | 11 | about 1,020 |

The main argument carries about half the post. The objections carry under a quarter.

## Title options

- From relay to handshake
- Scope as a handshake
- When the GC's agent talks to the sub's agent

## Hook

**Paragraph 1. Construction got less productive**
- **Point** Construction has lost productivity for two generations while the wider economy gained
- **Evidence** Value added per worker fell about 40% from 1970 to 2020, NBER 2023
- **Explain** One likely source is work passed between firms, where no single firm's tool reaches. *Branno's interpretation, not the paper's finding*
- **Link** Precon is where that handoff starts

## Main argument

**Paragraph 2. Precon runs as a relay**
- **Point** Scope moves between GC and sub as a relay, and each runner reads and retypes it
- **Evidence** The GC reads drawings and types a scope. The sub reads it again, redoes takeoff and types a proposal letter. The GC reads the letters and levels by hand
- **Evidence** An average project raised about 800 RFIs, with a median reply of 9.7 days. *Navigant 2013, pre-LLM, mostly Australian sample*
- **Explain** Each retype can drop or bend scope, and no step checks the one before
- **Link** Figure 1, top panel

**Paragraph 3. AI sped up the runners, not the relay**
- **Point** Today's AI makes each runner faster but leaves the relay intact
- **Evidence** About $174M went into AI precon tools from late 2024 to Oct 2026
- **Evidence** Procore, Provision and Belidor all ship agents that read drawings and draft scope
- **Explain** If both sides read the same drawings with separate agents, the scope is still rebuilt twice
- **Link** The gain comes from changing what passes between the agents

**Paragraph 4. The handshake**
- **Point** When the GC's agent output becomes the sub's agent input, the relay becomes a handshake
- **Evidence** The GC's agent sends scope as data, linked to sheets and spec sections
- **Evidence** The sub's agent checks it against the drawings and returns exclusions and questions as data
- **Evidence** The GC answers before bid. The sub prices. The GC levels proposals like for like
- **Explain** Questions arrive before price rather than after award, and people still approve, price and award
- **Link** Figure 1, bottom panel
- *Borrowed frame option. A network handshake confirms both ends agree before the payload moves*
- *Name the idea here and keep the name through the close*

**Paragraph 5. Why now**
- **Point** The plumbing for a handshake arrived in two years, where exchange standards took three decades
- **Evidence** The IFC effort began in 1994 and became an ISO standard in 2018
- **Evidence** MCP, an open protocol for connecting agents to tools, arrived in Nov 2024
- **Evidence** Autodesk, Bentley, Bluebeam and Trimble shipped or piloted agent connections in 2025 and 2026, and Procore bought Datagrid
- **Explain** Standards asked every firm to adopt one schema first. Agents can read each other's tools without that agreement. *Test this claim with a skeptical estimator*
- **Link** Figure 2. Plumbing is not adoption, which the objections test

**Paragraph 6. What the change is worth**
- **Point** The prize is waste spread across the chain, not hours inside one firm
- **Evidence** NIST put poor data exchange at $15.8B a year in 2002, about $41B at 2026 prices
- **Evidence** GCs and fabricators carried about $4B of it in 2002, roughly $12B at today's market size
- **Explain** That cost sits at handoffs between firms, so only a shared workflow can reach it
- **Link** Each objection is about that handoff too

## Objections

*Keep each to four short bullets*

**Paragraph 7. Bidding is not honest**
- **Point** Subs underbid and overstate capacity, and data will not change that
- **Evidence** On California paving contracts, renegotiating incomplete scope cost 7.5 to 14% of the winning bid, more than bidder markups
- **Explain** A handshake does not make a bidder honest. It makes each gap visible before award
- **Link** Visibility helps only if subs take part

**Paragraph 8. Subs need their own reason**
- **Point** Subs will not adopt a tool that mainly serves the GC
- **Evidence** Nearly all funded AI precon tools serve GCs. PataBid's $2M is the one sub-side round in the tally
- **Explain** The handshake pays the sub in reading time, and the sub's agent and pricing stay the sub's own
- **Link** *Belidor data on sub use would carry this paragraph*

**Paragraph 9. Who can rely on the data**
- **Point** Legal reliance on shared data is unsettled
- **Evidence** By default under A201 a party relies on a model at its own risk. AIA's E201 of 2022 lets one saved model version become a contract document
- **Explain** Contract forms already split live data from a frozen record
- **Link** That split decides what the PDF is for. *Summarize the forms, give no legal opinion. Agent price collusion is a lab result, raise it as a question*

## The record

**Paragraph 10. The PDF survives as the record**
- **Point** The PDF stays, as the record rather than the channel
- **Evidence** AIA defines a model version as unchanged once saved, and changes need a formal modification
- **Explain** Agents move the data. People sign and file the frozen version
- **Link** The workflow changes while the record stays familiar

## Outlook and close

**Paragraph 11. Precon in two to three years**
- **Point** Precon may run as a series of handshakes, with people at each decision
- **Evidence** Agent connections exist at the major vendors. The bid networks are still in pilots
- **Explain** Whoever opens the GC to sub channel first will likely set the format
- **Link** Close with plain instructions. GCs send scope as data beside the PDF. Subs ask for it. Owners write it into the BIM exhibit

## Figures

- **Lead figure** `charts/workflow_relay_handshake.png` shows today's relay beside the agent handshake. It sits with paragraphs 2 and 4
- **Second figure** `charts/timeline_standards_agents.png` shows three decades of standards beside two years of agent releases. It sits with paragraph 5
- **Alternates** `charts/nist_restated.png` is a stat card for paragraph 6. `charts/sheet_counts.png` is a unit chart of sheet growth
- All four are 1080 by 1350, the portrait size LinkedIn shows largest in the feed, exported at 2x

## Stat shortlist

- 40% lower value added per worker, 2020 against 1970, NBER 2023
- About 800 RFIs per project and a 9.7 day median reply, Navigant 2013. *Pre-LLM*
- About $174M into AI precon tools, Sep 2024 to Oct 2026, author tally
- $15.8B a year in 2002, about $41B at 2026 prices, NIST 2004 restated
- 7.5 to 14% of the winning bid lost to incomplete scope, AER 2014

## For Marc

- Anonymized product data. Conflicts per drawing set, RFIs generated, hours per scope package
- Which system the MCP connects to first, and whether GCs or subs use it first
- Any sub-side usage or time-saved data
- Permission to quote, and claims Belidor would rather not make
