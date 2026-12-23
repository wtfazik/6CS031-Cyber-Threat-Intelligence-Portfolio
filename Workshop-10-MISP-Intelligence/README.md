[← W09](../Workshop-09-MISP-Setup/README.md) · [Portfolio index](../README.md) · [W11 →](../Workshop-11-MISP-Analysis/README.md)

**6CS031   /   Week 10   /   MISP correlation**

# MISP correlation and campaign attribution

[Report in Word](Report.docx) · [Workshop in Word](Workshop.docx)

> **Finding**  MISP linked Formbook and AgentTesla through a Windows executable format. That single match gives me low confidence in a common campaign.
>
> **Decision**  Keep the cases separate and ask for independent delivery evidence before merging them.

## A common file type

My four unpublished events contained 38 attributes (Figure 1). Opening the correlation panel revealed one shared value, application/x-dosexec (Figures 2 and 3). The two files had different SHA-256 values, and the Formbook record described a decoded file. A file format can match across unrelated software. Different files can also appear in one campaign.

![The dashboard records four events, 38 attributes and four objects.](evidence/event-counts.png)

*Figure 1. The dashboard records four events, 38 attributes and four objects.*

![One event and one attribute appear in the correlation panel.](evidence/correlation.png)

*Figure 2. One event and one attribute appear in the correlation panel.*

![The matching field is the MIME type of a Windows executable.](evidence/shared-format.png)

*Figure 3. The matching field is the MIME type of a Windows executable.*

## An attribution test

Using the Diamond Model, I could describe a capability in each record. I found no shared infrastructure, victim or adversary in the correlation. I discounted the MIME match during triage. I left MISP’s settings unchanged, so the evidence cannot establish how an exclusion would affect other cases. For Mirai the recorded digest belongs to the unpacked file. The packed parent would need a separate comparison.

## Source and detection decisions

A format check could not resolve a spelling discrepancy in the fake installer case. I checked the hostname against Cyble’s September 2023 report and removed the extra letter from my record. I left detection off for both historical network indicators. If the domain appeared in current DNS logs, I would check for a matching installer process on that device before recommending a block. The eight ATT&CK labels describe the reported Cobalt Strike incident. I saw no evidence of local execution. A proposed STIX 2.1 export should preserve the source and the distinction between reported and observed behaviour.

## Checking the four imported events

I compared the private event list with the local API results, counting each file field once and recording separate attributes alongside it.

## Dashboard reconciliation

| Case | Fields + separate | Review finding |
| :--- | :--- | :--- |
| Fake installer / Cobalt Strike | 4 + 3 = 7 | One extra letter corrected |
| AgentTesla | 9 + 1 = 10 | Payment-themed executable |
| Formbook | 10 + 1 = 11 | Decoded executable |
| Mirai | 9 + 1 = 10 | Unpacked file, telfhash discrepancy |
| Total | 32 + 6 = 38 | Dashboard count matched |

[Download this table as CSV](evidence/observations.csv)

## ATT&CK entries recorded on the installer event

| Technique | Recorded label |
| :--- | :--- |
| T1566 | Phishing |
| T1036 | Masquerading |
| T1204 | User Execution |
| T1059 | Command and Scripting Interpreter |
| T1059.001 | PowerShell |
| T1202 | Indirect Command Execution |
| T1140 | Deobfuscate/Decode Files or Information |
| T1095 | Non-Application Layer Protocol |

[Download this table as CSV](evidence/assessment.csv)

The count reconciled despite a Mirai field mismatch. I recommend withholding that value from alerts pending review. PowerShell is a sub-technique of the interpreter entry, so eight labels do not imply eight distinct actions.

## Evidence and references

Local MISP dashboard, correlation panel, event comparison log and published incident metadata.

- [MISP Project. Data models](https://www.misp-project.org/datamodels/)
- [MISP Project. Galaxy clusters](https://github.com/MISP/misp-galaxy)
- [Caltagirone, Pendergast and Betz (2013). The Diamond Model of Intrusion Analysis](https://www.semanticscholar.org/paper/The-Diamond-Model-of-Intrusion-Analysis-Caltagirone-Pendergast/6ca4981f4f0c31f8af717d387fc9a1691be81353)
- [Cyble (2023). Cobalt Strike and the fake Sophos site](https://cyble.com/blog/covert-delivery-of-cobalt-strike-beacon-via-sophos-phishing-website/)
- [OASIS. STIX and TAXII](https://oasis-open.github.io/cti-documentation/)

---

[← W09](../Workshop-09-MISP-Setup/README.md) · [Portfolio index](../README.md) · [W11 →](../Workshop-11-MISP-Analysis/README.md)
