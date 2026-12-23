[Portfolio index](../README.md) · [W02 →](../Workshop-02-Maltego/README.md)

**6CS031   /   Week 01   /   Shodan**

# Service age and exposure decisions

[Report in Word](Report.docx) · [Workshop in Word](Workshop.docx)

> **Finding**  At review, the database observation was 18 days old. Even the more recent FTP response was a day older than its host summary.
>
> **Decision**  Give the database access review priority. The service owner needs to verify current permissions before anyone can assess data exposure.

## The date that changed my assessment

I reviewed the Shodan host record on 16 November 2026 to establish when the file transfer service had last responded. I had selected the second record from 1,285 results in the country search. It was a convenience sample of one. The summary showed 12 November (Figure 1). The FTP response carried an 11 November timestamp (Figure 2). Using the host date would have understated its age by a day. A rejected login told me how one attempt ended, leaving anonymous access unresolved.

![Host summary on the saved Shodan page, last seen 12 November.](evidence/host-date.png)

*Figure 1. Host summary on the saved Shodan page, last seen 12 November.*

![FTP response timestamp on the same page, 11 November at 14:17:23.](evidence/response-date.png)

*Figure 2. FTP response timestamp on the same page, 11 November at 14:17:23.*

## Limits of the database warning

The MongoDB banner in Figure 3 read “Authentication partially enabled”. That warning could justify a review even if the service accepted connections only from approved clients. The November review still referred to the 29 October observation. My notes list version 8.0.11, but the image shows no version. Assigning a vulnerability from those notes alone risks sending the owner to investigate the wrong release.

![The separate MongoDB banner reports partial authentication. It omits the software version.](evidence/database-warning.png)

*Figure 3. The separate MongoDB banner reports partial authentication. It omits the software version.*

## Scope of the review

I used indexed records without contacting either system. Public visibility gives me no authority to test access. The owner can compare the installed release with vendor advisories and check which client roles can read records. Those checks would change my assessment. Another visit to the same historical entry would not.

## Reconciling the search notes with the host record

I compared four aggregate counts from 29 October and measured the age of each dated observation in calendar days as of 16 November 2026. The search count describes matching records, so one machine can contribute several results.

## Search scope on 29 October

| Scope | Matches | Interpretation |
| :--- | :--- | :--- |
| Apache text match | 14,762,573 | Baseline across the index |
| TCP 21 across the index | 4,667,974 | Port alone cannot identify FTP |
| Great Britain, all services | 58,641,055 | Includes other software |
| Same term, Great Britain and TCP 80 | 161,213 | 1.09% of the baseline |

[Download this table as CSV](evidence/observations.csv)

## Service evidence at review

| Record | Observed | Risk and owner action |
| :--- | :--- | :--- |
| Host summary | 12 Nov · 4 days | A newer host date may obscure an older service record. Check the response. |
| FTP, TCP 21 | 11 Nov · 5 days | Continued need is unclear. Confirm clients and transport protection. |
| MongoDB, TCP 27017 | 29 Oct · 18 days | Permissions are uncertain. Review roles and network restrictions. |

[Download this table as CSV](evidence/assessment.csv)

Dividing 161,213 by 14,762,573 gives 1.09% after rounding. Both conditions changed together. I cannot attribute the difference to geography or to the port alone.

## What the index could miss

A separate search for an exact banner phrase returned no matches. A service might identify itself differently or have changed since the last observation. That result gave me no basis to declare the service absent. I used the browser for this exercise and did not run the optional command-line task.

## From an observation to a decision

I would close the database review only after the owner confirmed that the approved clients and roles match the current configuration. For file transfer, I would first check for an active business dependency. An unused service can be retired without disrupting a client.

## Evidence and references

Search notes from 29 October 2026 and saved Shodan records reviewed on 16 November 2026.

- [Shodan Help Center. What is Shodan?](https://help.shodan.io/the-basics/what-is-shodan)
- [Shodan Help Center. Search query fundamentals](https://help.shodan.io/the-basics/search-query-fundamentals)

---

[Portfolio index](../README.md) · [W02 →](../Workshop-02-Maltego/README.md)
