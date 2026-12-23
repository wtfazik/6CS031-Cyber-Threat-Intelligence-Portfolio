[← W01](../Workshop-01-Shodan/README.md) · [Index](../README.md) · [W03 →](../Workshop-03-ANYRUN/README.md)

**6CS031   /   Week 02   /   Maltego**

# Who drew the connection?

[Report in Word](Report.docx) · [Workshop in Word](Workshop.docx) · [Observations in CSV](evidence/observations.csv)

My first Maltego graph seemed to connect two performers with the same city. Opening the saved GraphML changed my reading of it. One path went through an agency. I could establish where the agency had an office. The graph gave me no basis for placing either person’s home there.

![Discovery graph • seven links. Transform results 2, Added by hand 5.](evidence/comparison.svg)

## Which results survived review?

The two name searches suggested 17 articles for one person and two for the other. I retained one per person after comparing their professional profiles. In the company graph, all 24 search links started at the organisation. I could verify the founder names against its history, but I had used that very page to draw the links.

The saved image also predates the company search. That matters when someone wants to know which automatic searches I actually completed. I could not substantiate the separate enrichment steps from the image.

## What an archive count misses

The archive listed 165 captures. Maltego returned 24 snapshots, and connection warnings and HTTP 425 responses prevented me from verifying the historical contact details. Next time I would log which captures opened successfully before comparing years. A failed retrieval can look remarkably like a change to a website.

## Which links came from Maltego?

I counted links in four saved GraphML files and separated the relationships that Maltego returned from those I added after reviewing public sources. The two footprint graphs are different views of the same investigation.

| Graph and node count | Automated links | Manual links |
| :--- | :--- | :--- |
| Discovery, 9 nodes | 2 | 5 |
| Full footprint, 37 nodes | 30 | 5 |
| Presentation view, 13 nodes | 7 | 4 |
| Organisation, 33 nodes | 24 | 10 |

I retained two of the 24 archive snapshots in the presentation view. The full file preserves the other 22. I also checked four founder labels against the company history. Because I used that page to draw the links, agreement checks transcription. Independent confirmation would require another source.

## Sources and scope

Four local Maltego graph exports and a session log from 12 November 2026. Personal identifiers and contact details are omitted.

- [Funicular Films • Company history](https://funicularfilms.com/about-us/)
- [Maltego • Product documentation](https://docs.maltego.com/)

---

[← W01](../Workshop-01-Shodan/README.md) · [Index](../README.md) · [W03 →](../Workshop-03-ANYRUN/README.md)
