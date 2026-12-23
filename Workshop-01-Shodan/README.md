[Index](../README.md) · [W02 →](../Workshop-02-Maltego/README.md)

**6CS031   /   Week 01   /   Shodan**

# Three dates on one host page

[Report in Word](Report.docx) · [Workshop in Word](Workshop.docx) · [Observations in CSV](evidence/observations.csv)

On 16 November 2026 I opened a Shodan host record and nearly gave the FTP response the wrong date. The summary said 12 November. The response itself came from 11 November. For an administrator asking when that particular service was last visible, I needed the response date.

![Age at review • calendar days. Host summary 4, FTP reply 5, Database entry 18.](evidence/comparison.svg)

## A warning worth checking

The database search result contained the phrase “Authentication partially enabled”. My notes also recorded MongoDB 8.0.11, although the saved search image did not show a version. When I checked again in November the entry still carried the 29 October date. Counting that visit as independent evidence would have overstated how recently anyone had observed the service.

The FTP reply recorded a rejected login. It left anonymous access unresolved. I used only the indexed observations and made no connection to either host.

## What I would ask the owner

I would check which database roles can read which records and compare the approved clients with the current network rules. For FTP my first question would be whether anyone still depends on the service. An old search result is enough to start that conversation. Only the owner can confirm what is exposed today.

## How old was each service observation?

I compared the counts in my October search notes with the timestamps on two saved Shodan records. I measured age in calendar days at the November review, using the observation date beside each service response.

| Evidence | Recorded result | Interpretation |
| :--- | :--- | :--- |
| Apache search | 14,762,573 matches | Several records can describe one machine. |
| With two filters | 161,213 matches | The second search retained 1.09% of the initial count. |
| Host summary | 4 days old | The summary reflects the latest observation for the host. |
| File transfer response | 5 days old | Using the host date would make this response appear one day newer. |
| Database entry | 18 days old | The later review still displayed the October observation. |

Both search conditions changed together, so I could not isolate their individual effects. For the database, I would ask the owner for current access rules. The older warning alone could not tell me whether anyone had read a record.

## Sources and scope

Search notes from 29 October and saved host observations reviewed on 16 November 2026.

- [Shodan • What is Shodan?](https://help.shodan.io/the-basics/what-is-shodan)
- [Shodan • Search query fundamentals](https://help.shodan.io/the-basics/search-query-fundamentals)

---

[Index](../README.md) · [W02 →](../Workshop-02-Maltego/README.md)
