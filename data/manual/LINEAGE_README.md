# Lineage table, status

`lineage_events.csv` lists the corporate events that link DD350-era companies to today's big five, Lockheed Martin, RTX, General Dynamics, Boeing and Northrop Grumman.

- Rows marked PENDING_SOURCE are hypotheses written from general knowledge to organize the sourcing work. They are not evidence and no analysis may use them until their status is SOURCED.
- Allowed sources. The DoD 100 Companies reports' own parent and subsidiary listings, cited by source_id and page, which show ownership at fiscal year end. SEC filings on EDGAR, cited by accession number. Company filings that state a dated history count only if they are SEC filings.
- `target_share_to_big5`. full means the firm's defense business ended inside the big five. partial means part left it, so the firm counts only through sourced subsidiary lines, or else goes to the UNCERTAIN class. none_after or leaves_big5 marks business that exited.
- Union rule. PREREG A2 measures the lineage of the five together, so moves between two of the five, such as GD Fort Worth to Lockheed, do not change lineage share.
