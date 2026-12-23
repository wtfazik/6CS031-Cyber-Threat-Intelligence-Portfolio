[← W05](../Workshop-05-IDS/README.md) · [Index](../README.md) · [W07 →](../Workshop-07-Wazuh-Deployment/README.md)

**6CS031   /   Week 06   /   Onion services and attribution**

# What could I tell the board?

[Report in Word](Report.docx) · [Workshop in Word](Workshop.docx) · [Observations in CSV](evidence/observations.csv) · [Board briefing](../Presentation/Board-briefing.pdf)

In a simulated extortion case the sender claimed a link to LockBit and said customer records had been copied. I used my onion service diagram to work out which part of that story a client could actually verify.

![My planned speaking time • minutes. Opening 1, Business impact 1, Decision 2.](evidence/comparison.svg)

## What the connection establishes

The client checks a signed descriptor and learns where to send an introduction request. The introduction point passes that request on. The two circuits meet at the rendezvous point. Even a successful handshake at a lookalike address would only authenticate the service at that address.

Timing and volume might give an observer a reason to investigate. I would want independent evidence before naming an operator. A personal sign-in could reveal information about a user that the network itself had concealed.

## My part of the briefing

I planned the opening, business impact and decision slides. I would ask the board to appoint an investigation lead, preserve records and agree a reporting time. Before recommending isolation I would ask which services depend on the affected systems. Evidence of data movement or an imminent outage would bring the update forward.

## From onion service evidence to a board decision

I compared my protocol diagram with the three slides I drafted for a simulated extortion briefing. For each claim I recorded what the source could establish and which decision still needed evidence.

| Source in my work | What it supports | What I would do next |
| :--- | :--- | :--- |
| Diagram, introduction | A relay forwards the meeting request. | Keep the relay separate from the service operator in my analysis. |
| Diagram, handshake | The client can authenticate the expected service. | Verify the sender’s identity independently. |
| Opening slide, one minute | The scenario includes a demand and a threat of disclosure. | List data theft as an open question. |
| Impact slide, one minute | Isolation could interrupt dependent services. | Ask operations staff to check dependencies. |
| Decision slide, two minutes | The board can authorise evidence preservation immediately. | Request an update within 24 hours. |

My four minutes formed part of a planned 15-minute briefing. I would bring the update forward if evidence indicated an imminent outage or data theft. This exercise used a diagram and a draft scenario. I collected no live site observations.

![My diagram follows the introduction request and shows where the two circuits meet.](evidence/rendezvous.png)

*My diagram follows the introduction request and shows where the two circuits meet.*

## Sources and scope

My protocol diagram and individual speaking plan for a simulated group exercise. The scenario makes no claim about an actual incident.

- [Tor Project • Rendezvous specification](https://spec.torproject.org/rend-spec/)
- [Tor Project • Browser safety](https://support.torproject.org/tor-browser/security/using-tb-safely/)
- [Dingledine et al. • Tor, §6](https://www.usenix.org/legacy/events/sec04/tech/full_papers/dingledine/dingledine_html/)

---

[← W05](../Workshop-05-IDS/README.md) · [Index](../README.md) · [W07 →](../Workshop-07-Wazuh-Deployment/README.md)
