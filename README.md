![6CS031 Cyber Threat Intelligence, University of Wolverhampton. Nine SSH logins in the journal, six matched after collection began.](Portfolio/overview.svg)

# Cyber Threat Intelligence

**University of Wolverhampton · 6CS031 · 2026/27**  
[Read all eleven investigations](Portfolio/Final-Portfolio.md) · [Word portfolio](Portfolio/Final-Portfolio.docx) · [PDF](Portfolio/Final-Portfolio.pdf) · [Board briefing](Presentation/Board-briefing.pdf)

I thought three SSH logins were missing. When I put the Ubuntu journal next to the Wazuh export, I found that all three happened before collection began. The more puzzling result was the last alert. It appeared 48 seconds before the login it described.

[Follow the timeline in Week 8](Workshop-08-Wazuh-Detection/README.md) or [check the four classifiers in Week 5](Workshop-05-IDS/experiment/README.md).

## Workshop index

Each week opens in GitHub. The report explains my decision. The workshop sheet contains the observations behind it, with the same table available as a CSV.

| Week | Investigation | What I found | Word copies |
| :--- | :--- | :--- | :--- |
| W01 | [Shodan](Workshop-01-Shodan/README.md) | A database entry was already 18 days old when I reviewed it. | [Report](Workshop-01-Shodan/Report.docx) · [Workshop](Workshop-01-Shodan/Workshop.docx) |
| W02 | [Maltego](Workshop-02-Maltego/README.md) | Five of the seven discovery links came from my own research. | [Report](Workshop-02-Maltego/Report.docx) · [Workshop](Workshop-02-Maltego/Workshop.docx) |
| W03 | [ANY.RUN and VirusTotal](Workshop-03-ANYRUN/README.md) | A 58-second sandbox recording ended short of proof of delivery. | [Report](Workshop-03-ANYRUN/Report.docx) · [Workshop](Workshop-03-ANYRUN/Workshop.docx) |
| W04 | [STRIDE and Microsoft TMT](Workshop-04-Threat-Modelling/README.md) | A return path added a 66th threat to the attendance model. | [Report](Workshop-04-Threat-Modelling/Report.docx) · [Workshop](Workshop-04-Threat-Modelling/Workshop.docx) |
| W05 | [DREAD and intrusion detection](Workshop-05-IDS/README.md) | The forest made nine errors while the tree caught one more rare case. | [Report](Workshop-05-IDS/Report.docx) · [Workshop](Workshop-05-IDS/Workshop.docx) |
| W06 | [Onion services and attribution](Workshop-06-Dark-Web/README.md) | A service handshake gave me no name to put in a board briefing. | [Report](Workshop-06-Dark-Web/Report.docx) · [Workshop](Workshop-06-Dark-Web/Workshop.docx) |
| W07 | [Wazuh on Windows](Workshop-07-Wazuh-Deployment/README.md) | The guest produced fewer alerts and all 32 critical inventory findings. | [Report](Workshop-07-Wazuh-Deployment/Report.docx) · [Workshop](Workshop-07-Wazuh-Deployment/Workshop.docx) |
| W08 | [SSH monitoring](Workshop-08-Wazuh-Detection/README.md) | Ubuntu recorded nine successful logins. Wazuh accounted for six. | [Report](Workshop-08-Wazuh-Detection/Report.docx) · [Workshop](Workshop-08-Wazuh-Detection/Workshop.docx) |
| W09 | [MISP deployment](Workshop-09-MISP-Setup/README.md) | Five healthy containers answered only the first part of the question. | [Report](Workshop-09-MISP-Setup/Report.docx) · [Workshop](Workshop-09-MISP-Setup/Workshop.docx) |
| W10 | [MISP correlation](Workshop-10-MISP-Intelligence/README.md) | A shared file type connected two events without linking their campaigns. | [Report](Workshop-10-MISP-Intelligence/Report.docx) · [Workshop](Workshop-10-MISP-Intelligence/Workshop.docx) |
| W11 | [MISP review and sharing](Workshop-11-MISP-Analysis/README.md) | Three new records accounted for the change from 38 to 69 attributes. | [Report](Workshop-11-MISP-Analysis/Report.docx) · [Workshop](Workshop-11-MISP-Analysis/Workshop.docx) |

## Three checks worth repeating

- **What counts as a link?** In [Week 2](Workshop-02-Maltego/README.md), I separated the links I drew from those returned by Maltego. In [Week 10](Workshop-10-MISP-Intelligence/README.md), a MISP correlation came down to a common file format.
- **What changes the ranking?** The [IDS experiment](Workshop-05-IDS/experiment/README.md) includes the original confusion matrices and a repeat run. The forest made the fewest errors, but the tree caught one extra rare case.
- **What changed between dashboards?** In [Week 11](Workshop-11-MISP-Analysis/README.md) I reconciled 31 additional attributes before importing anything again. This was my extension of the Week 10 exercise.

## Lab environment

I used saved Shodan observations, Maltego exports and sandbox reports for the first three investigations. I modelled the attendance and withdrawal scenarios in Microsoft Threat Modeling Tool and compared the IDS models in Python. The monitoring exercises used VMware, Windows 11, Ubuntu and Wazuh. I ran MISP locally with Docker Compose.

## Data and authorship

These are public versions of my own lab reports and evidence sheets. The charts summarise recorded values. Selected original figures appear alongside the observations. I have kept raw logs, personal details, course handouts and sample files out of this repository.

The [board briefing](Presentation/Board-briefing.pdf) covers my contribution to a simulated exercise. The MISP events stayed local. References accompany each investigation.
