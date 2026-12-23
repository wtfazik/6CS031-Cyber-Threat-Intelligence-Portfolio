[← W05](../Workshop-05-IDS/README.md) · [Portfolio index](../README.md) · [W07 →](../Workshop-07-Wazuh-Deployment/README.md)

**6CS031   /   Week 06   /   Onion services and attribution**

# Onion services and the LockBit claim

[Report in Word](Report.docx) · [Workshop in Word](Workshop.docx) · [My three board slides](../Presentation/Board-briefing.pdf)

> **Finding**  The simulated demand threatened to publish customer records. The sender’s claimed LockBit affiliation and possession of the data both remained unverified.
>
> **Decision**  Treat the potential impact as serious. Preserve records now and withhold attribution pending independent evidence.

## Limits of service authentication

I traced the connection in Figure 2 to see what the client learns. The introduction point forwards the request. The service joins the rendezvous relay, which returns the handshake response to the client in RENDEZVOUS2. A successful handshake authenticates the service at the chosen address. A convincing imitation at a different address can pass its own check. Neither result establishes who wrote a demand. Traffic patterns can narrow an investigation, and a personal sign-in can reveal identity even when the network conceals a location.

## Competing explanations

The classroom case describes LockBit affiliates using stolen logins or phishing, copying records and encrypting files. International authorities disrupted key infrastructure in February 2024 during Operation Cronos. An affiliate and an impersonator could both invoke the same name. Even a genuine ransom message leaves the extent of data loss open.

## A decision before attribution

I drafted the opening, business impact and decision slides (Figure 1). Separating those three questions kept the response proportionate. The security lead can investigate possible transfers while operations staff check which services isolation might interrupt. Credible evidence of data movement or an imminent outage warrants an earlier board update.

![My closing slide for the simulated briefing. It asks for an owner and a deadline.](evidence/decision.png)

*Figure 1. My closing slide for the simulated briefing. It asks for an owner and a deadline.*

## Evidence thresholds for the board briefing

I compared my protocol diagram with the group’s eight-slide plan. I marked each statement as a scenario fact, an inference or an open question, then identified who could resolve it.

![My revised sequence diagram, simplified from the Tor specification. The rendezvous relay forwards the service response in step 6.](evidence/rendezvous.png)

*Figure 2. My revised sequence diagram, simplified from the Tor specification. The rendezvous relay forwards the service response in step 6.*

## Assessing the sender’s claims

| Evidence | Assessment | Follow-up |
| :--- | :--- | :--- |
| Extortion demand | Threat made in the scenario | Preserve the message. |
| Claim of stolen records | Copying remains unverified | Review transfer records. |
| Timing similarity | Possible link between flows | Seek independent corroboration. |
| Interrupted access | Availability issue | Check dependencies and duration. |

[Download this table as CSV](evidence/observations.csv)

## Planned contributions

| Slides | Responsibility | Purpose |
| :--- | :--- | :--- |
| 1–2 | My opening | Demand and conditional impact |
| 3–4 | Case reviewer | Reported behaviour and checks |
| 5 | Modelling lead | Customer data flows |
| 6–7 | Response lead | Owners and escalation triggers |
| 8 | My recommendation | Appoint a lead and request an update |

[Download this table as CSV](evidence/assessment.csv)

The plan allocated four of the fifteen minutes to my contribution. The board would receive an update within 24 hours. This was a planning exercise with no live site observations.

## What the client verifies

A v3 address encodes an identity key, checksum and version. The client checks the signed descriptor before using an introduction point. The two circuits meet at the rendezvous relay. I would compare the complete address against a trusted copy before relying on the service identity.

## Evidence and references

My onion service diagram, draft board briefing and classroom material on LockBit. The financial institution scenario is fictional.

- [Tor Project. Onion service protocol, section 4](https://github.com/torproject/torspec/blob/main/rend-spec-v3.txt)
- [MITRE ATT&CK. LockBit](https://attack.mitre.org/software/S1202/)
- [National Crime Agency. International disruption of LockBit, February 2024](https://www.nationalcrimeagency.gov.uk/news/nca-leads-international-investigation-targeting-worlds-most-harmful-ransomware-group)

---

[← W05](../Workshop-05-IDS/README.md) · [Portfolio index](../README.md) · [W07 →](../Workshop-07-Wazuh-Deployment/README.md)
