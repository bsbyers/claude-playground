# Outline

Bullets only. Figures trace to `stats.csv`. Verification notes for Branno are set in italics.

## Title options

- The PDF is a record, not a channel
- Scope as data
- When the GC's agent talks to the sub's agent

## Name the idea

- Candidate handles for the core idea are scope handshake, agent-to-agent scope and machine scope
- Pick one and use it from the hook onward

## Hook

- In 2002, drawings drawn in software still went to trades for bidding on paper
- NIST put the cost of poor data exchange at $15.8B a year, in 2002 dollars
- At 2026 prices that is about $41B. Scaled to today's market it is about $47B
- *Restatement of a 2004 estimate. Keep the original figure visible*
- Alternative hook. One architect's tower set grew from 126 sheets in 1987 to 768 in 2005, for twice the building

## The PDF problem today

- Design data lives in models. Bid data still moves as sheets
- Sheet counts grew sixfold while the information in them got thinner, per the AIA author
- MasterFormat grew from 16 to 50 divisions in 2004 to hold more project data
- GC tools now use AI to rebuild from PDFs what the model already held
- About $174M has gone into AI precon tools since late 2024, most of it to read PDFs better
- Bluebeam, a PDF company, is among the first AEC firms to ship an MCP server
- *No study measures how much model data a PDF drops. Avoid the word most*

## A borrowed frame

- Options for Branno
- The PDF as lossy compression. Each handoff discards structure the receiver must guess back
- Retail EDI as precedent. Large buyers made suppliers adopt it. *Verify before use*
- The frame should explain why AI changes the incentive, not only the format

## What changes when the GC's AI output becomes the sub's AI input

- The GC's agent writes scope as structured data, linked to sheets and spec sections
- The sub's agent checks that scope against the drawings before anyone prices it
- The sub's agent returns inclusions, exclusions and clarifications as data
- Bid leveling becomes a comparison of fields rather than a reading of letters
- Autodesk, Bentley, Bluebeam and Trimble have shipped or piloted MCP servers in 2025 and 2026
- None yet connects a GC's scope to a sub's estimate
- The bid networks own that channel and have been slowest to open it
- Belidor is building an MCP for both sides. *Confirm wording with Marc*

## Objection one. Bidding is not honest

- Concede it. Subs underbid and overstate capacity to win work
- On California paving contracts, renegotiating incomplete scope cost 7.5 to 14% of the winning bid
- Bidder markups were much smaller than that
- Scope gaps cost more than strategic bidding does
- Structured scope makes each exclusion explicit and comparable
- Data does not make a bidder honest. It makes a gap visible before award
- *Vendor survey, Aug 2026. 48.5% of 200 subs missed margin on four or more of their last ten jobs. Weak*

## Objection two. What is in it for subs

- Concede it. Nearly all AI precon funding builds GC tools
- PataBid's $2M is the one sub-side round in the tally
- Subs answer a small share of invitations. *Vendor figure 9 to 15%. Weak*
- Reading the package is the sub's cost, and it is unpaid
- An agent that triages a package in minutes lets a sub bid more or decline faster
- A sub's agent that receives structured scope reads less and prices sooner
- The sub keeps its own pricing logic. Only scope crosses the line
- *Belidor data on sub use would make this section*

## Objection three. Legal status

- By default under A201, relying on a model is at the relying party's risk
- AIA retired its 2013 BIM documents in July 2024
- E201-2022 lets one saved model version become a Contract Document
- That version stays fixed until a formal modification replaces it
- ConsensusDocs 301 works whether or not a model is a contract document
- A newer risk is that pricing agents can drift toward collusive prices without instruction
- *Lab result, arXiv, revised Aug 2026. Frame as a question for counsel, not a finding*
- *Summarize the forms. Give no legal opinion*

## Why the PDF survives as the frozen record

- A contract needs a version that cannot change
- The AIA already defines a model version as unchanged once saved
- The PDF is a good record and a poor channel
- Data moves between agents. The PDF gets signed and filed
- Standards like IFC stalled on incentives and liability, not only on technology
- Concede that AI changes neither on its own
- What changes is the cost of reading another party's format
- *Test this claim with a skeptical estimator before publishing*

## Precon in two to three years

- Hedge every line here
- GC scope may ship as data and PDF together
- Sub agents may triage invitations before an estimator opens them
- Bid networks may open agent endpoints or lose the channel to them
- Contracts may name a model version and a scope dataset as the record
- Construction value added per worker fell about 40% from 1970 to 2020
- Precon data exchange is one concrete place to start reversing it

## Close

- Plain instruction to the reader
- GCs publish scope as data beside the PDF
- Subs ask for it
- Owners write it into the BIM exhibit

## Stat shortlist

- $15.8B a year in 2002 dollars, NIST 2004. About $41B at 2026 prices
- 126 to 768 sheets, one architect, 1987 and 2005, AIA Best Practices
- 7.5 to 14% of the winning bid lost to incomplete contracts, AER 2014
- About $174M into AI precon tools, Sep 2024 to Oct 2026, author tally
- 40% lower value added per worker, 2020 against 1970, NBER 2023
- 796 RFIs per project and a 9.7 day median reply, Navigant 2013. *Pre-LLM, mostly Australian sample*

## Chart candidates

- `charts/nist_restated.png` shows the 2002 figure beside two 2026 restatements
- `charts/sheet_counts.png` shows sheet counts in two sets from one architect

## For Marc

- Anonymized product data. Conflicts per drawing set, RFIs generated, hours per scope package
- Which system the MCP connects to first, and whether GCs or subs use it first
- Permission to quote, and claims Belidor would rather not make
- Any sub-side usage or time-saved data
