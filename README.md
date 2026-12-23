![6CS031 Cyber Threat Intelligence, University of Wolverhampton. Nine SSH logins in the journal, six matched after collection began.](Portfolio/overview.svg)

# Cyber Threat Intelligence

**University of Wolverhampton · 6CS031 · 2026/27**  
**[All 11 weekly reports in one Word document](report.docx)**

[Read all eleven investigations](Portfolio/Final-Portfolio.md) · [Word portfolio](Portfolio/Final-Portfolio.docx) · [PDF](Portfolio/Final-Portfolio.pdf) · [Board briefing](Presentation/Board-briefing.pdf)

I thought Wazuh had lost three SSH logins. All three happened before collection started. The harder question was why the next six logins spanned **112 seconds in Ubuntu and only 5.299 seconds in Wazuh**. A fixed difference between clocks would have preserved the interval.

[Follow the six timestamps in Week 8](Workshop-08-Wazuh-Detection/README.md) · [Review the five-fold IDS experiment](Workshop-05-IDS/experiment/README.md) · [Inspect the MISP release decision](Workshop-11-MISP-Analysis/README.md)

## Workshop index

Each investigation opens with the finding and the decision it supports. The workshop tables link to CSV copies. Open an image to inspect the original excerpt at full size.

| Week | Investigation | Finding | Word copies |
| :--- | :--- | :--- | :--- |
| W01 | [Shodan](Workshop-01-Shodan/README.md) | The database warning was 18 days old when I reviewed it. | [Report](Workshop-01-Shodan/Report.docx) · [Workshop](Workshop-01-Shodan/Workshop.docx) |
| W02 | [Maltego](Workshop-02-Maltego/README.md) | Five of the seven discovery links came from my own review. | [Report](Workshop-02-Maltego/Report.docx) · [Workshop](Workshop-02-Maltego/Workshop.docx) |
| W03 | [ANY.RUN and VirusTotal](Workshop-03-ANYRUN/README.md) | The recorded mail exchange stops short of delivery. | [Report](Workshop-03-ANYRUN/Report.docx) · [Workshop](Workshop-03-ANYRUN/Workshop.docx) |
| W04 | [STRIDE and Microsoft TMT](Workshop-04-Threat-Modelling/README.md) | Case 66 has matching endpoints and a “Deleted” interaction. | [Report](Workshop-04-Threat-Modelling/Report.docx) · [Workshop](Workshop-04-Threat-Modelling/Workshop.docx) |
| W05 | [DREAD and intrusion detection](Workshop-05-IDS/README.md) | Extra Trees avoided 12 misses at a cost of 69 more false alarms than Random Forest. | [Report](Workshop-05-IDS/Report.docx) · [Workshop](Workshop-05-IDS/Workshop.docx) |
| W06 | [Onion services and attribution](Workshop-06-Dark-Web/README.md) | The service handshake leaves the sender of a demand unidentified. | [Report](Workshop-06-Dark-Web/Report.docx) · [Workshop](Workshop-06-Dark-Web/Workshop.docx) |
| W07 | [Wazuh on Windows](Workshop-07-Wazuh-Deployment/README.md) | The guest produced 15% of alerts and all 32 critical inventory findings. | [Report](Workshop-07-Wazuh-Deployment/Report.docx) · [Workshop](Workshop-07-Wazuh-Deployment/Workshop.docx) |
| W08 | [SSH monitoring](Workshop-08-Wazuh-Detection/README.md) | Six matched logins span 112 seconds in Ubuntu and 5.299 in Wazuh. | [Report](Workshop-08-Wazuh-Detection/Report.docx) · [Workshop](Workshop-08-Wazuh-Detection/Workshop.docx) |
| W09 | [MISP deployment](Workshop-09-MISP-Setup/README.md) | Five services recovered. Access from another organisation remains untested. | [Report](Workshop-09-MISP-Setup/Report.docx) · [Workshop](Workshop-09-MISP-Setup/Workshop.docx) |
| W10 | [MISP correlation](Workshop-10-MISP-Intelligence/README.md) | A shared executable type offered little evidence of a common campaign. | [Report](Workshop-10-MISP-Intelligence/Report.docx) · [Workshop](Workshop-10-MISP-Intelligence/Workshop.docx) |
| W11 | [MISP review and sharing](Workshop-11-MISP-Analysis/README.md) | A review of 31 additions explained two conflicting dashboard totals. | [Report](Workshop-11-MISP-Analysis/Report.docx) · [Workshop](Workshop-11-MISP-Analysis/Workshop.docx) |

## Decisions that changed after checking the evidence

- In [Week 5](Workshop-05-IDS/experiment/README.md) logistic regression missed the fewest attacks on the original test. Extra Trees missed the fewest across five folds. The experiment includes all 40 fits across two versions of the dataset and an independent calculation from the saved matrices.
- In [Week 7](Workshop-07-Wazuh-Deployment/README.md) the busiest endpoint looked like the obvious priority. The guest had all [32 critical findings](Workshop-07-Wazuh-Deployment/evidence/inventory.csv), despite producing fewer alerts.
- In [Week 10](Workshop-10-MISP-Intelligence/README.md) a shared file format looked like a link between campaigns. The two records supported only a format match. In Week 11 I extended the same exercise with three new records and a [redacted sharing preview](Workshop-11-MISP-Analysis/evidence/preview.json).

## Evidence and scope

I used Shodan records, Maltego exports and sandbox reports, then modelled attendance and withdrawal risks in Microsoft Threat Modeling Tool. My lab ran Windows and Ubuntu in VMware with Wazuh and a local Docker deployment of MISP. Each week cites the records and external references behind the analysis.

The public edition includes selected screen excerpts, diagrams and derived tables. I omitted private logs, account details, raw indicators, sample files and course handouts. The [board briefing](Presentation/Board-briefing.pdf) contains my slides 1, 2 and 8 from a fictional exercise. The MISP events stayed local. Proposed checks and transfers are labelled as such.

[Repository on GitHub](https://github.com/wtfazik/6CS031-Cyber-Threat-Intelligence-Portfolio)
