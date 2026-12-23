[← W09](../Workshop-09-MISP-Setup/README.md) · [Index](../README.md) · [W11 →](../Workshop-11-MISP-Analysis/README.md)

**6CS031   /   Week 10   /   MISP correlation**

# One match, two different files

[Report in Word](Report.docx) · [Workshop in Word](Workshop.docx) · [Observations in CSV](evidence/observations.csv)

MISP linked my Formbook record to an AgentTesla event. I opened the correlation because I wanted to know what I could reasonably pass to the next shift. The only shared value was application/x-dosexec, a common format for Windows executables.

![Attributes in four MISP events. File object fields 32, Standalone attributes 6.](evidence/comparison.svg)

## How specific was the match?

The SHA-256 values differed. In the Formbook case the filename referred to a decoded file, so I also had to check which stage I was comparing. Different files could belong to one campaign, but the common format gave me little reason to join these records. I would look for independent evidence of a shared delivery source.

I also checked the installer case against Cyble’s September 2023 report. A spelling discrepancy changed the domain. I corrected the entry and left automatic detection off for the two network indicators. I would want current local evidence before recommending a block. The installer event linked Cobalt Strike to eight ATT&CK entries from the reported incident.

## What I left unresolved

The comparison log flagged the Mirai telfhash value. I would leave that field out of alerts while checking the unpacked file against its source. The four events remained unpublished. They describe public reports and give me no evidence of a local infection.

## Reconciling four MISP file records

I split the dashboard total into fields held inside each file object and attributes stored separately. The local comparison log gave me a second check on the values imported from public reports.

| Record in the event list | File fields and separate attributes | Result of review |
| :--- | :--- | :--- |
| Installer | 4 + 3 = 7 | I corrected a spelling discrepancy against the original incident report. |
| Payment-themed executable | 9 + 1 = 10 | The comparison log recorded no field differences. |
| Decoded executable | 10 + 1 = 11 | The correlation panel showed only a common executable format shared with the payment-themed file. |
| Unpacked executable | 9 + 1 = 10 | The comparison log flagged one field for separate review. |
| All four records | 32 + 6 = 38 | The sum agreed with the dashboard. |

A count alone would have missed the discrepancy in the unpacked file. I would withhold the disputed value from alerts. I also kept the two Windows cases separate because a shared format provides little evidence of a common campaign.

![The MISP panel lists one shared value, the Windows executable format.](evidence/correlation.png)

*The MISP panel lists one shared value, the Windows executable format.*

## Sources and scope

Four local MISP events, my comparison log, the Cyble incident report and public MalwareBazaar metadata.

- [Cyble • Fake installer report, 2023](https://cyble.com/blog/covert-delivery-of-cobalt-strike-beacon-via-sophos-phishing-website/)
- [MISP • Data model](https://www.misp-project.org/datamodels/)

---

[← W09](../Workshop-09-MISP-Setup/README.md) · [Index](../README.md) · [W11 →](../Workshop-11-MISP-Analysis/README.md)
