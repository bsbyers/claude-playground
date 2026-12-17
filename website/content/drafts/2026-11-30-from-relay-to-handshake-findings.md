---
title: 'From relay to handshake: findings (research companion)'
subtitle: ''
date: '2026-11-30'
source: claude-playground
original_url: null
branch: claude/wonderful-volta-ihh9bl
repo_path: belidor-post/findings.md
tags:
- construction
- ai-agents
- research-notes
summary: Research notes and checked statistics behind the Belidor guest post outline.
note: Research notes; references stats.csv and charts that live only on the branch.
author: Brandon S. Byers, D.Sc.
status: draft
license: © Brandon S. Byers. All rights reserved.
word_count: 1794
---

# Findings

Research for the Belidor guest post on AI-to-AI scope exchange. Compiled 30 Nov 2026. Every figure here is in `stats.csv` with its page reference, data year, publication year and strength rating. Pre-LLM means the data predates late 2022.

## 1. Verifying the stat bank

Most of the academic and primary sources hold up. NIST, Goolsbee and Syverson, Bajari Houghton and Tadelis, the AIA E201 article, the MasterFormat article, the arXiv collusion paper and the JLL release all say what the hand-off says. Four items need correcting. The NIST share for GCs is 0.86 percent of receipts, not about 1 percent, and the report's overall range is 1 to 2 percent of revenue. The Navigant $1,080 per RFI is an estimate built from an assumed 8 hours per RFI and rates from three US firms, and its 796 RFIs per project come from an Aconex sample that is 79 percent Australian and New Zealand projects. The 21.9 percent no-reply figure appears only inside a chart and could not be confirmed. The civils.ai page no longer carries the 30 to 40 hours claim. The three Autodesk blog figures, 6 percent, 51 percent and the $177B page, could not be opened because Autodesk blocks automated readers. I found the $177.5B figure in the original PlanGrid and FMI PDF instead. The JD Supra summary of A201 is gone. The AGC 8.9 percent PPI figure could not be matched. The nearest BLS series gives 8.8 percent.

**Strongest support.** NIST says outright that in 2002 drawings went to trades for bids on paper even when software produced them. That is the thesis in one sentence, from a federal report.
**Strongest refutation.** Many of the punchiest numbers in circulation, such as the RFI costs, the 97 percent accuracy and the $177B, are vendor estimates or rest on a narrow sample. A skeptical estimator who checks will find that.

## 2. Updating the NIST figure

No newer US interoperability estimate with a public method exists. The newest bad-data figure is Autodesk and FMI's $1.85 trillion global estimate for 2020. It is a vendor survey of about 3,900 people, and the summaries do not show its method. I therefore restated NIST two ways in `analysis/nist_restatement.py`. At 2026 prices, using the BEA nonresidential structures deflator, $15.8B becomes $41.1B. Goods-only PPI gives $40.0B and CPI gives $29.2B. Scaled to the 2025 market, nonresidential spending outside highways nearly tripled from $389B to $1,162B nominal, so $15.8B becomes $47.2B. GCs would carry about $5.4B and fabricators and suppliers about $6.6B. Both figures restate a 2004 estimate. Neither is a new measurement.

**Strongest support.** If the waste rate held, a $40B to $47B annual order of magnitude is defensible and the original stays visible.
**Strongest refutation.** Two thirds of NIST's cost sits with owners in operations, which tracks the building stock rather than new spending. And 2002 predates cloud document platforms, so some of that waste is already gone.

## 3. A newer RFI benchmark

I found no 2020 to 2026 RFI benchmark with a public method. The 2013 Navigant report remains the most cited source, and later vendor blogs recycle it. Hanna, Tadt and Whited reported 7.7 days on nine Wisconsin highway projects in 2012, which I saw only secondhand. Vendor blogs cite a 2025 AGC delivery report and a 2025 Dodge study on RFIs, but I could not find either report. The gap is itself a finding. The industry keeps quoting a pre-LLM, mostly Australian sample.

**Strongest support.** Even on Navigant's assumptions, RFI handling runs to about $860,000 and 6,368 hours on an average project.
**Strongest refutation.** Navigant's cost per RFI is an assumption rather than a measurement. Its sample drops projects with fewer than 100 RFIs, which inflates the average.

## 4. Document volume growth

The best anchor is a pair of drawing sets from one architect, published in AIA Best Practices. A 1987 36-story residential tower had 126 sheets. A 2005 64-story tower of about twice the floor area had 768. Architectural sheets went from 38 to 354. The author attributes the growth to computerized drafting and says the information conveyed got worse. MasterFormat's jump from 16 to 50 divisions in 2004 shows the same pressure in specifications. I found no dataset of sheet counts or spec page counts over time.

**Strongest support.** Six times the sheets for twice the building is vivid, and the AIA published it.
**Strongest refutation.** It is one firm and two projects. It shows that volume grows, but the author's own point is that more sheets do not mean more information.

## 5. PDF dependence

I found no survey measuring the share of bid documents exchanged as PDF, and no study quantifying how much model data a PDF drops. NIST in 2004 described paper as the governing medium. The NBS 2025 report has BIM adoption near seven in ten UK respondents but no question on bid formats. Recent market behavior is the best indirect evidence. Bluebeam, a PDF company, is the AEC incumbent that has shipped an MCP server most visibly, and its June 2026 acquisition of mbue was described by mbue's founder as joining a company that has spent decades working deeply with PDFs. AI drawing review startups such as Buildcheck, LightTable and Firmus all ingest PDFs.

**Strongest support.** Capital is flowing to tools that read PDFs, which implies the PDF is still the main exchange format in bidding.
**Strongest refutation.** The claim that a PDF strips most of a model's data is unquantified. A skeptic can say the PDF carries exactly what the contract needs.

## 6. MCP and agent landscape

Every major vendor moved in 2025 and 2026, mostly on the design side and mostly in preview. Autodesk released its first public MCP servers on 15 Apr 2026, all in tech preview, for Revit, Fusion and product help, with none listed for Autodesk Construction Cloud or BuildingConnected. Bentley ships MCP servers for STAAD.Pro and MicroStation, and opened MicroStation's to all 2026.2 users on 18 Nov 2026. Bluebeam's Revu 21.9 and later has an MCP server in its Max tier, extended to Claude, Copilot CLI and AnythingLLM on 9 Jun 2026. Trimble has piloted Agent Studio since Nov 2025 and announced a SketchUp MCP connector in Apr 2026, but I found no MCP server for Trimble Connect. Procore bought Datagrid on 20 Jan 2026, and its developer docs describe Agentic APIs in a design partner pilot. Nemetschek describes MCP as a collaboration backbone beside IFC and BCF, with Archicad's server in beta.

**Strongest support.** The plumbing for agent-to-agent exchange now exists at every major vendor, and Nemetschek frames MCP as the successor to IFC-style exchange.
**Strongest refutation.** None of it connects a GC's scope output to a sub's estimating system today. The bid networks, BuildingConnected and Procore, are the slowest to open, and they own the GC to sub channel.

## 7. AI precon funding

I counted 15 announced rounds from Sep 2024 to Oct 2026 for AI estimating, takeoff, scoping, drawing review and bid tools, totaling $173.9M. Of that, $93.5M I confirmed directly in Construction Dive roundups. The rest comes from secondary summaries of press releases. Adjacent tools for contract review, field documents and procurement add $72.5M. Undisclosed acquisitions are excluded, namely Procore and Datagrid, Bluebeam and Firmus, and Bluebeam and mbue. The table is in `analysis/data/funding_tally.md`. Coverage of 2024 is thin, so treat the total as a floor.

**Strongest support.** Investors funded roughly $170M of AI precon tools in about two years, and $97.5M of it came in 2025 alone.
**Strongest refutation.** Almost all of it funds GC-side tools that read PDFs better. Only PataBid's $2M is explicitly for subs. That supports Marc's concern that the market is building for one side.

## 8. Sub-side evidence

Hard data on subs is scarce and mostly vendor-sourced. ConstructConnect says commercial GCs get responses from 9 to 15 percent of invited subs, a figure drawn from its own GC interviews. A PlanHub 2023 survey has 55 percent of subs seldom bidding for GCs they do not know. A consultant survey of more than 2,000 contractors found under 10 percent track their hit ratio. A RiffleCM survey from Aug 2026 has 48.5 percent of 200 subs missing their bid margin on four or more of their last ten jobs. Provision cites an ASPE survey saying estimators spend 38 percent of their time per bid on document review, but I could not find the survey. The Autodesk 51 percent figure stayed unverified. The strongest academic evidence is Bajari, Houghton and Tadelis. On Caltrans paving work, adaptation costs from incomplete contracts were 7.5 to 14 percent of the winning bid, far larger than bidders' markups.

**Strongest support.** Incomplete scope costs bidders more than strategic markup does. A machine-readable scope that a sub's own agent can check before pricing addresses the larger cost, and it answers Marc's honesty point directly.
**Strongest refutation.** Subs decline most invitations already, often for capacity reasons. A tool that floods them with more readable bid packages may raise GC coverage without raising sub margins.

## 9. Legal context

This is a summary of the published forms, not a legal opinion. AIA retired its 2013 BIM documents, including E203 and G202, on 31 Jul 2024, and its 2022 family replaces them. E201-2022 lets the parties name a single saved version of a model portion as a Contract Document. It stays fixed until a formal modification issues a new version, and reliance is limited to uses named in the BIM Execution Plan. E202-2022 is the same exhibit for projects where models are not contract documents. Under A201-2017, secondary summaries agree that relying on a model without agreed protocols is at the relying party's own risk. I did not check the exact wording against the form. ConsensusDocs 301, in its November 2015 edition, works whether or not a model is a contract document, and it appears to leave precedence between model and drawings to the parties. The arXiv collusion paper adds a legal question the forms do not cover. Pricing agents on both sides of a bid could drift toward supracompetitive prices without instruction.

**Strongest support.** The contract forms already treat the legal record as a frozen version, separate from the live data. That matches the claim that the PDF survives as the record while machine-readable data does the work.
**Strongest refutation.** The default still puts reliance risk on the user of the data. Until a sub can rely on the GC's machine-readable scope, the PDF stays the document that counts.

## Gaps worth closing with Marc

- Belidor product data would be the only first-party, post-LLM evidence in the post, for example conflicts found per drawing set, RFIs generated or hours per scope package.
- No public source measures how long a sub spends reading a bid package. Even a small Belidor or customer sample would be new.
