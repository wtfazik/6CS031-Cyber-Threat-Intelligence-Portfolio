[← W01](../Workshop-01-Shodan/README.md) · [Portfolio index](../README.md) · [W03 →](../Workshop-03-ANYRUN/README.md)

**6CS031   /   Week 02   /   Maltego**

# Confidence in a Maltego affiliation graph

[Report in Word](Report.docx) · [Workshop in Word](Workshop.docx)

> **Finding**  Five of the seven links in my discovery graph came from my own review. Only two came directly from Maltego.
>
> **Decision**  Report the documented professional connection with moderate confidence. Exclude inferences about residence or current ownership.

## A search result and a judgement

Two name searches yielded 19 candidate articles between them. I kept one article per person after comparing professional profiles. The distinction between a tool result and a manual decision mattered when I followed a location back to an agency office. That office says where the representative works. The person’s home remained outside the evidence.

## Two kinds of missing data

The archive listed 165 captures. Maltego returned 24 snapshot entities (Figure 1). HTTP 425 responses and connection warnings prevented me from verifying a historical contact. I cannot tell how many pages contained one. I also lack a record of the individual Google searches, result expansion and IBM Watson enrichment. Those steps remain unverified.

![The footprint graph shows 24 purple snapshot nodes in the upper cluster. The lower cluster contains contact categories.](evidence/snapshots.png)

*Figure 1. The footprint graph shows 24 purple snapshot nodes in the upper cluster. The lower cluster contains contact categories.*

## Confidence and privacy

I saved the company graph at 16:28, before the 16:32:53 search. Figure 2 shows the manual connections. Matching four labels to the page I had transcribed checked my accuracy. It supplied no independent confirmation. I kept the graph structure and omitted personal names and contact details from the public version.

![The company graph links the About and Team pages to manually added entities. The crop excludes names.](evidence/affiliation-edges.png)

*Figure 2. The company graph links the About and Team pages to manually added entities. The crop excludes names.*

## Provenance of graph links and search results

I compared the session log with four GraphML exports from Maltego Graph Desktop 4.14.0. I rated a directly observed count high and a relationship supported only by one publisher moderate.

## Saved graphs

| View | Nodes | Transform links | Manual links |
| :--- | :--- | :--- | :--- |
| Discovery | 9 | 2 | 5 |
| Full footprint | 37 | 30 | 5 |
| Presentation | 13 | 7 | 4 |
| Organisation | 33 | 24 | 10 |

[Download this table as CSV](evidence/observations.csv)

## Transform results and checks

| Transform or source | Result | Confidence in the stated finding |
| :--- | :--- | :--- |
| Search Page Titles | 2 and 17 candidates | Moderate for identity after profile checks |
| To Email Addresses | 2 matched the agency page | High for the published listings |
| To Phone Numbers | 3 of 4 matched, including a fax | High for those three entries |
| To Snapshots | 24 snapshots, 2 shown in the short graph | High for count, low for historical contact details |
| Search Web | 24 links from the company node | High for search origin |
| About and Team pages | 4 founder labels checked | Moderate for founding roles |

[Download this table as CSV](evidence/assessment.csv)

The two footprint files overlap. Adding their counts would double-count evidence. The archive and company searches each returned 24 results in separate tasks.

## Evidence and references

Four GraphML exports and the Maltego session log, 12 November 2026. Times are local to the session (UTC+5).

- [Maltego. Product documentation](https://docs.maltego.com/)
- [Maltego. Beginner’s guide to setting up a desktop account](https://www.maltego.com/blog/beginners-guide-to-maltego-setting-up-maltego-community-edition-ce/)

---

[← W01](../Workshop-01-Shodan/README.md) · [Portfolio index](../README.md) · [W03 →](../Workshop-03-ANYRUN/README.md)
