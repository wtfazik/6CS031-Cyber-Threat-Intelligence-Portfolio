[← W03](../Workshop-03-ANYRUN/README.md) · [Index](../README.md) · [W05 →](../Workshop-05-IDS/README.md)

**6CS031   /   Week 04   /   STRIDE and Microsoft TMT**

# Whose attendance record came back?

[Report in Word](Report.docx) · [Workshop in Word](Workshop.docx) · [Observations in CSV](evidence/observations.csv)

I traced a student’s request from the Canvas portal through the attendance application to SQL and back. The model contained only two information disclosure cases alongside 32 potential privilege escalations. The smaller category raised the question I wanted to test first.

![Threats in my model. Awaiting investigation 12, Not started 54.](evidence/comparison.svg)

## Two different permissions

For threat 65 I would check whether the application can query only the tables it needs. A perfectly legitimate query could still return rows for several students. I added threat 66 to capture what could happen when the portal chooses which record to display.

The tool marked the interaction as deleted. The saved flow identifier and endpoints still matched the response. I would reopen the diagram and confirm the association before exporting the review again. The export also predates my updated note on staff VPN authorisation.

## A test with a clear failure condition

I would give two test accounts different attendance histories, switch accounts and inspect both the returned data and the cached view. If either showed the first student’s details to the second, I would keep the case open. The twelve proposed controls in this model still need testing.

## Reconciling the attendance threat model

I compared the exported threat list with my diagram of 13 elements and 26 directed flows. The six STRIDE categories below cover all 65 generated threats and the disclosure scenario I added. I selected two cases per category for review.

| STRIDE category | Model entries | Proposed check |
| :--- | :--- | :--- |
| Spoofing | 6 | Reject an unverified database peer. |
| Tampering | 13 | Save a name containing an apostrophe without changing another row. |
| Repudiation | 4 | Trace a disputed edit to its actor, time and outcome. |
| Information disclosure | 2 | Switch test accounts and check the cached attendance view. |
| Denial of service | 9 | Measure whether database connections recover after demand falls. |
| Elevation of privilege | 32 | Deny staff access when directory membership is uncertain. |

The export shows 12 entries awaiting investigation and 54 awaiting initial review. The application marked one attendance interaction as deleted, although its endpoints matched the saved response flow. I would reconcile that discrepancy before testing the controls. None of the proposed checks has a recorded pass.

![My model shows 66 threats. The selected attendance response has a missing interaction link.](evidence/interaction.png)

*My model shows 66 threats. The selected attendance response has a missing interaction link.*

## Sources and scope

My attendance portal diagram, threat list and exported model report from 12 November 2026. The model describes a scenario.

- [Microsoft Learn • Threat Modeling Tool](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-getting-started)

---

[← W03](../Workshop-03-ANYRUN/README.md) · [Index](../README.md) · [W05 →](../Workshop-05-IDS/README.md)
