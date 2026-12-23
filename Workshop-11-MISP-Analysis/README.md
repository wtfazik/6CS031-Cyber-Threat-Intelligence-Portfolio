[← W10](../Workshop-10-MISP-Intelligence/README.md) · [Index](../README.md)

**6CS031   /   Week 11   /   MISP review and sharing**

# Why I stopped before importing again

[Report in Word](Report.docx) · [Workshop in Word](Workshop.docx) · [Observations in CSV](evidence/observations.csv)

The Week 11 guide repeated Week 10. I extended my existing MISP work with three further records and kept the earlier installer event intact. Two dashboard views then gave me different totals. Before adding anything else I counted the fields in each new object.

![MISP attribute reconciliation. Earlier total 38, Added fields and links 31, Reconciled total 69.](evidence/comparison.svg)

## What a match would mean

For the AsyncRAT ZIP archive, a matching mail gateway record could establish that the archive reached the gateway. I would still check whether anyone extracted it and whether a process started on the device. For the LummaStealer executable I would check process starts directly. For the RemcosRAT script I would look at script host records and child processes.

I verified the three file hashes against the source metadata. The family names remained the source’s classifications. I did not handle any samples.

## A smaller handover

I previewed five fields per record locally. I chose the hash, file type, source link, reported signature and handling label. Before sharing I would agree how the recipient should report a match without naming a user. I sent nothing. The original events and the three additions remained unpublished in MISP.

## Accounting for 31 additional attributes

I extended the earlier MISP exercise with three unpublished records based on public metadata. When the dashboard totals differed, I checked each new object against the event list before deciding whether an entry was missing.

| Evidence source | Observed count | Contribution to the check |
| :--- | :--- | :--- |
| Seven-day dashboard | 38 attributes | The display still showed the earlier total. |
| Windows executable | 10 file fields and 1 source reference | 11 additional attributes |
| ZIP archive | 9 file fields and 1 source reference | 10 additional attributes |
| JavaScript file | 9 file fields and 1 source reference | 10 additional attributes |
| Combined event records | 28 file fields and 3 source references | 31 additional attributes |
| 24-hour dashboard | 69 attributes | The displayed count agreed with 38 + 31. |

The records explain the entire increase. The two dashboard views alone cannot establish why one showed an earlier count. A separate local preview contained three rows of five public fields each. I did not send that preview or download any samples.

## Sources and scope

My follow-up event list, dashboard views and local JSON preview. Only aggregate findings appear here.

- [FIRST • Traffic Light Protocol 2.0](https://www.first.org/tlp/)
- [MISP • Data model](https://www.misp-project.org/datamodels/)

---

[← W10](../Workshop-10-MISP-Intelligence/README.md) · [Index](../README.md)
