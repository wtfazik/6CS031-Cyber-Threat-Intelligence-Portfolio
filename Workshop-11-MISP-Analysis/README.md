[← W10](../Workshop-10-MISP-Intelligence/README.md) · [Portfolio index](../README.md)

**6CS031   /   Week 11   /   MISP review and sharing**

# MISP record counts and release criteria

[Report in Word](Report.docx) · [Workshop in Word](Workshop.docx) · [Redacted JSON preview](evidence/preview.json)

> **Finding**  The seven-day display showed 38 attributes while the daily view showed 69. The event records account for all 31 additions.
>
> **Decision**  Avoid a duplicate import. Hold external release until the receiving team confirms its purpose and review date.

## The dashboard discrepancy

With identical filters and a common end time, the weekly count should equal or exceed the daily count. Figures 1 and 2 show separate captures. A stale widget could explain the difference, but I lack a simultaneous refresh with identical filters. I used the underlying event totals to check completeness.

![The seven-day view retained four events and 38 attributes.](evidence/weekly-counts.png)

*Figure 1. The seven-day view retained four events and 38 attributes.*

![The daily view showed seven events and 69 attributes.](evidence/daily-counts.png)

*Figure 2. The daily view showed seven events and 69 attributes.*

## A local API check

I created three events manually and used the local MISP API to add file objects, Malpedia clusters and source links and check the saved values. The three SHA-256 values matched the original records. The only field differences involved letter case in TLSH. The family labels came from MalwareBazaar. I handled no samples.

## Conditions for sharing

Figure 3 shows organisation-only access alongside TLP:CLEAR. I prepared a local JSON preview and sent nothing. My proposed recipient is a partner security operations team. I have high confidence in the transcription and lower confidence in the reported family labels. I propose a 30-day review period, then expiry unless fresh evidence supports renewal. I would use STIX 2.1 to describe the evidence and TAXII over HTTPS for an approved exchange with a verified recipient. I would ask the recipient for the matching file type and execution evidence without including user identities.

![The event’s distribution setting limits visibility despite TLP:CLEAR.](evidence/distribution.png)

*Figure 3. The event’s distribution setting limits visibility despite TLP:CLEAR.*

## File evidence and a limited sharing preview

I extended Week 10 using the same worksheet. I counted the fields and source references on each new event. I then compared the sum with the original four records and inspected the local preview.

## Three additions to the existing data

| Reported family | Fields + source | Evidence still needed |
| :--- | :--- | :--- |
| LummaStealer | 10 + 1 = 11 | Executable process start |
| AsyncRAT | 9 + 1 = 10 | Archive extraction and execution |
| RemcosRAT | 9 + 1 = 10 | Script host and child processes |
| New records | 28 + 3 = 31 | 38 earlier + 31 new = 69 |

[Download this table as CSV](evidence/observations.csv)

## Release review

| Check | Recorded outcome |
| :--- | :--- |
| Local preview | 3 records with 5 fields each |
| Public copy | File digests and source locations withheld |
| Distribution | All three remained unpublished |
| Transfer | No external delivery |

[Download this table as CSV](evidence/assessment.csv)

A matching ZIP at a mail gateway cannot establish execution. In the Pyramid of Pain, exact file matches are easy to lose when content changes. Following the extraction and process history gives the recipient a second way to investigate.

## Why the archive needs a different check

I enabled detection on the archive digest. Renaming the ZIP can leave that value intact, while repacking can change it. I would distinguish a gateway match from extraction on a device and check the extracted files against process records.

The preview has one row per event with the file digest, type, reported signature, source and handling label. I removed digests and source locations from the public copy. A recipient would need the approved original to check a match.

## Evidence and references

Two local dashboard captures, MISP API comparison results and an unpublished JSON preview.

- [MISP Project. Data models](https://www.misp-project.org/datamodels/)
- [FIRST. Traffic Light Protocol 2.0](https://www.first.org/tlp/)
- [Bianco (2013). The Pyramid of Pain](https://detect-respond.blogspot.com/2013/03/the-pyramid-of-pain.html)
- [OASIS. STIX and TAXII](https://oasis-open.github.io/cti-documentation/)

---

[← W10](../Workshop-10-MISP-Intelligence/README.md) · [Portfolio index](../README.md)
