# Cyber Threat Intelligence

**University of Wolverhampton   /   6CS031   /   2026–27**

[Portfolio index](../README.md) · [Word](Final-Portfolio.docx) · [PDF with bookmarks](Final-Portfolio.pdf)

I used saved lab evidence to examine exposure, attribution, monitoring and sharing. Each decision is limited to the available records. The screenshots are selected excerpts. I withheld raw indicators and personal details. Week 11 continues the previous MISP exercise.

## Contents

- [Week 01 · Service age and exposure decisions](#week-01)
- [Week 02 · Confidence in a Maltego affiliation graph](#week-02)
- [Week 03 · Evidence for attempted credential collection](#week-03)
- [Week 04 · Attendance disclosure across a trust boundary](#week-04)
- [Week 05 · Withdrawal risk and detection errors](#week-05)
- [Week 06 · Onion services and the LockBit claim](#week-06)
- [Week 07 · Windows alert volume and patch priority](#week-07)
- [Week 08 · SSH collection gaps and conflicting clocks](#week-08)
- [Week 09 · MISP readiness and event visibility](#week-09)
- [Week 10 · MISP correlation and campaign attribution](#week-10)
- [Week 11 · MISP record counts and release criteria](#week-11)

## Week 01

**Shodan   /   Service age and exposure decisions**

[Report in Word](../Workshop-01-Shodan/Report.docx) · [Workshop in Word](../Workshop-01-Shodan/Workshop.docx)

> **Finding**  At review, the database observation was 18 days old. Even the more recent FTP response was a day older than its host summary.
>
> **Decision**  Give the database access review priority. The service owner needs to verify current permissions before anyone can assess data exposure.

### The date that changed my assessment

I reviewed the Shodan host record on 16 November 2026 to establish when the file transfer service had last responded. I had selected the second record from 1,285 results in the country search. It was a convenience sample of one. The summary showed 12 November (Figure 1). The FTP response carried an 11 November timestamp (Figure 2). Using the host date would have understated its age by a day. A rejected login told me how one attempt ended, leaving anonymous access unresolved.

![Host summary on the saved Shodan page, last seen 12 November.](../Workshop-01-Shodan/evidence/host-date.png)

*Figure 1. Host summary on the saved Shodan page, last seen 12 November.*

![FTP response timestamp on the same page, 11 November at 14:17:23.](../Workshop-01-Shodan/evidence/response-date.png)

*Figure 2. FTP response timestamp on the same page, 11 November at 14:17:23.*

### Limits of the database warning

The MongoDB banner in Figure 3 read “Authentication partially enabled”. That warning could justify a review even if the service accepted connections only from approved clients. The November review still referred to the 29 October observation. My notes list version 8.0.11, but the image shows no version. Assigning a vulnerability from those notes alone risks sending the owner to investigate the wrong release.

![The separate MongoDB banner reports partial authentication. It omits the software version.](../Workshop-01-Shodan/evidence/database-warning.png)

*Figure 3. The separate MongoDB banner reports partial authentication. It omits the software version.*

### Scope of the review

I used indexed records without contacting either system. Public visibility gives me no authority to test access. The owner can compare the installed release with vendor advisories and check which client roles can read records. Those checks would change my assessment. Another visit to the same historical entry would not.

### Reconciling the search notes with the host record

I compared four aggregate counts from 29 October and measured the age of each dated observation in calendar days as of 16 November 2026. The search count describes matching records, so one machine can contribute several results.

### Search scope on 29 October

| Scope | Matches | Interpretation |
| :--- | :--- | :--- |
| Apache text match | 14,762,573 | Baseline across the index |
| TCP 21 across the index | 4,667,974 | Port alone cannot identify FTP |
| Great Britain, all services | 58,641,055 | Includes other software |
| Same term, Great Britain and TCP 80 | 161,213 | 1.09% of the baseline |

[Download this table as CSV](../Workshop-01-Shodan/evidence/observations.csv)

### Service evidence at review

| Record | Observed | Risk and owner action |
| :--- | :--- | :--- |
| Host summary | 12 Nov · 4 days | A newer host date may obscure an older service record. Check the response. |
| FTP, TCP 21 | 11 Nov · 5 days | Continued need is unclear. Confirm clients and transport protection. |
| MongoDB, TCP 27017 | 29 Oct · 18 days | Permissions are uncertain. Review roles and network restrictions. |

[Download this table as CSV](../Workshop-01-Shodan/evidence/assessment.csv)

Dividing 161,213 by 14,762,573 gives 1.09% after rounding. Both conditions changed together. I cannot attribute the difference to geography or to the port alone.

### What the index could miss

A separate search for an exact banner phrase returned no matches. A service might identify itself differently or have changed since the last observation. That result gave me no basis to declare the service absent. I used the browser for this exercise and did not run the optional command-line task.

### From an observation to a decision

I would close the database review only after the owner confirmed that the approved clients and roles match the current configuration. For file transfer, I would first check for an active business dependency. An unused service can be retired without disrupting a client.

### Evidence and references

Search notes from 29 October 2026 and saved Shodan records reviewed on 16 November 2026.

- [Shodan Help Center. What is Shodan?](https://help.shodan.io/the-basics/what-is-shodan)
- [Shodan Help Center. Search query fundamentals](https://help.shodan.io/the-basics/search-query-fundamentals)

[Back to contents](#contents)

## Week 02

**Maltego   /   Confidence in a Maltego affiliation graph**

[Report in Word](../Workshop-02-Maltego/Report.docx) · [Workshop in Word](../Workshop-02-Maltego/Workshop.docx)

> **Finding**  Five of the seven links in my discovery graph came from my own review. Only two came directly from Maltego.
>
> **Decision**  Report the documented professional connection with moderate confidence. Exclude inferences about residence or current ownership.

### A search result and a judgement

Two name searches yielded 19 candidate articles between them. I kept one article per person after comparing professional profiles. The distinction between a tool result and a manual decision mattered when I followed a location back to an agency office. That office says where the representative works. The person’s home remained outside the evidence.

### Two kinds of missing data

The archive listed 165 captures. Maltego returned 24 snapshot entities (Figure 1). HTTP 425 responses and connection warnings prevented me from verifying a historical contact. I cannot tell how many pages contained one. I also lack a record of the individual Google searches, result expansion and IBM Watson enrichment. Those steps remain unverified.

![The footprint graph shows 24 purple snapshot nodes in the upper cluster. The lower cluster contains contact categories.](../Workshop-02-Maltego/evidence/snapshots.png)

*Figure 1. The footprint graph shows 24 purple snapshot nodes in the upper cluster. The lower cluster contains contact categories.*

### Confidence and privacy

I saved the company graph at 16:28, before the 16:32:53 search. Figure 2 shows the manual connections. Matching four labels to the page I had transcribed checked my accuracy. It supplied no independent confirmation. I kept the graph structure and omitted personal names and contact details from the public version.

![The company graph links the About and Team pages to manually added entities. The crop excludes names.](../Workshop-02-Maltego/evidence/affiliation-edges.png)

*Figure 2. The company graph links the About and Team pages to manually added entities. The crop excludes names.*

### Provenance of graph links and search results

I compared the session log with four GraphML exports from Maltego Graph Desktop 4.14.0. I rated a directly observed count high and a relationship supported only by one publisher moderate.

### Saved graphs

| View | Nodes | Transform links | Manual links |
| :--- | :--- | :--- | :--- |
| Discovery | 9 | 2 | 5 |
| Full footprint | 37 | 30 | 5 |
| Presentation | 13 | 7 | 4 |
| Organisation | 33 | 24 | 10 |

[Download this table as CSV](../Workshop-02-Maltego/evidence/observations.csv)

### Transform results and checks

| Transform or source | Result | Confidence in the stated finding |
| :--- | :--- | :--- |
| Search Page Titles | 2 and 17 candidates | Moderate for identity after profile checks |
| To Email Addresses | 2 matched the agency page | High for the published listings |
| To Phone Numbers | 3 of 4 matched, including a fax | High for those three entries |
| To Snapshots | 24 snapshots, 2 shown in the short graph | High for count, low for historical contact details |
| Search Web | 24 links from the company node | High for search origin |
| About and Team pages | 4 founder labels checked | Moderate for founding roles |

[Download this table as CSV](../Workshop-02-Maltego/evidence/assessment.csv)

The two footprint files overlap. Adding their counts would double-count evidence. The archive and company searches each returned 24 results in separate tasks.

### Evidence and references

Four GraphML exports and the Maltego session log, 12 November 2026. Times are local to the session (UTC+5).

- [Maltego. Product documentation](https://docs.maltego.com/)
- [Maltego. Beginner’s guide to setting up a desktop account](https://www.maltego.com/blog/beginners-guide-to-maltego-setting-up-maltego-community-edition-ce/)

[Back to contents](#contents)

## Week 03

**ANY.RUN and VirusTotal   /   Evidence for attempted credential collection**

[Report in Word](../Workshop-03-ANYRUN/Report.docx) · [Workshop in Word](../Workshop-03-ANYRUN/Workshop.docx)

> **Finding**  The sandbox recorded credential alerts and a mail connection. It left successful collection and delivery unconfirmed.
>
> **Decision**  Prioritise a comparison with server acceptance logs before escalating the incident as a data loss.

### Process history and the mail exchange

In a 58-second Windows 10 recording, I traced RegSvcs.exe back to the parent process that created four temporary files. The child’s timeline and alerts appear in Figures 1 and 2. The sandbox identified Agent Tesla in memory and reported possible credential access. I could verify a request to encrypt the mail session (Figure 3). I saw no receipt for a delivered message.

![Child process timeline from the Agent Tesla session, beginning 712 milliseconds into the run.](../Workshop-03-ANYRUN/evidence/process-timeline.png)

*Figure 1. Child process timeline from the Agent Tesla session, beginning 712 milliseconds into the run.*

![The process panel shows memory detections and possible collection. The mapping table covers selected evidence across four cases.](../Workshop-03-ANYRUN/evidence/process-alerts.png)

*Figure 2. The process panel shows memory detections and possible collection. The mapping table covers selected evidence across four cases.*

![The recorded STARTTLS request concerns transport encryption. Message delivery remains unverified.](../Workshop-03-ANYRUN/evidence/mail-request.png)

*Figure 3. The recorded STARTTLS request concerns transport encryption. Message delivery remains unverified.*

### Limits of attribution

Using the Diamond Model, I could describe a suspected collection capability and the mail infrastructure it contacted. The recording identified neither the operator nor a real victim. The mail server’s location adds no reliable evidence about the operator. That distinction kept me from treating an infrastructure observation as attribution.

### Separate execution histories

My public ANY.RUN searches for two other files returned no analysis in the 16 May to 12 November 2026 window. I used matching VirusTotal reports instead. For the second file, two service entries justify checking for a start after reboot. A fourth case, AsyncRAT, showed scheduled activity. Its network signature left exploitation unresolved. I kept each case separate because the reports can combine observations from different runs.

### Indicator inventory and ATT&CK assessment

I reconciled the 16 entries in my CSV with my 17-entry manual register. The additional item is a shared resolver from the second file report. The counts below preserve each indicator category without publishing values.

### Indicator inventory

| Case | Count | Observed categories |
| :--- | :--- | :--- |
| Agent Tesla | 5 | 2 file digests, mail domain, network endpoint, process |
| DcRAT label | 3 | File digest, domain, dropped file |
| Gulpix or Sfuzuan labels | 6 | 2 file digests, 2 domains, 2 services |
| AsyncRAT | 3 | File digest, 2 domains |

[Download this table as CSV](../Workshop-03-ANYRUN/evidence/observations.csv)

### Eight selected ATT&CK mappings

| Case | Technique | Basis and confidence |
| :--- | :--- | :--- |
| Agent Tesla | T1012 · Query Registry | Observed registry reads |
| Agent Tesla | T1071.003 · Mail Protocols | Mail observed, command use uncertain |
| DcRAT | T1562 · Impair Defenses | Reported Defender changes |
| DcRAT | T1056 · Input Capture | Tag only, collection uncertain |
| DcRAT | T1053 · Scheduled Task/Job | Reported technique tag |
| Gulpix / Sfuzuan | T1543 · Create or Modify System Process | Two service entries, startup unverified |
| Gulpix / Sfuzuan | T1112 · Modify Registry | Recorded Internet setting change |
| AsyncRAT | T1053.005 · Scheduled Task | Scheduled activity in separate report |

[Download this table as CSV](../Workshop-03-ANYRUN/evidence/assessment.csv)

VirusTotal recorded 65 of 72 detections for the first comparison file and 61 of 71 for the second. These ratios measure engine agreement. They cannot establish persistence or transfer.

### Evidence and references

ANY.RUN process and network captures, two VirusTotal behaviour reports and a manual indicator register reviewed on 12 November 2026.

- [MITRE ATT&CK. Query Registry](https://attack.mitre.org/techniques/T1012/)
- [MITRE ATT&CK. Mail Protocols](https://attack.mitre.org/techniques/T1071/003/)
- [ANY.RUN. Malware analysis reporting](https://any.run/cybersecurity-blog/malware-analysis-report/)
- [Caltagirone, Pendergast and Betz (2013). The Diamond Model of Intrusion Analysis](https://www.semanticscholar.org/paper/The-Diamond-Model-of-Intrusion-Analysis-Caltagirone-Pendergast/6ca4981f4f0c31f8af717d387fc9a1691be81353)

[Back to contents](#contents)

## Week 04

**STRIDE and Microsoft TMT   /   Attendance disclosure across a trust boundary**

[Report in Word](../Workshop-04-Threat-Modelling/Report.docx) · [Workshop in Word](../Workshop-04-Threat-Modelling/Workshop.docx)

> **Finding**  Two disclosure cases exposed a gap in my attendance model. Database permissions alone cannot guarantee that the portal returns the right student’s record.
>
> **Decision**  Keep the response case open until the model link is reconciled and two accounts pass a separation test.

### Tracing the return path

I followed a request through the Canvas portal to the attendance application and SQL store in Figure 1. Students enter over HTTPS and staff through a VPN. They use separate directory paths. Even if the application can query only the attendance table, that table still holds rows for many students. The portal must restrict what each account receives.

![The data flow diagram shows 13 elements and 26 directed flows. The dashed outline marks the data centre trust boundary.](../Workshop-04-Threat-Modelling/evidence/attendance-flow.png)

*Figure 1. The data flow diagram shows 13 elements and 26 directed flows. The dashed outline marks the data centre trust boundary.*

### Reviewing generated threats

Privilege escalation accounted for 32 of 66 entries. The generator evaluates individual interactions, so similar warnings can recur across flows. I compared two distinct decisions, request integrity at the portal and group membership at the VPN. I found no basis to dismiss the other 30 as duplicates. Their frequency alone cannot set priorities.

### The unresolved link

I added case 66 to capture disclosure on the return path. Analysis View says “Deleted” (Figure 2), although the stored endpoints and flow reference match the response. The export also predates my revised VPN note. A fresh export and a test that checks both returned fields and the cached page after switching accounts are still needed.

![The selected disclosure case remains in a list of 66 threats. Its interaction field reads “Deleted”.](../Workshop-04-Threat-Modelling/evidence/interaction.png)

*Figure 2. The selected disclosure case remains in a list of 66 threats. Its interaction field reads “Deleted”.*

### Twelve proposed controls and residual concerns

I reconciled 65 generated entries and one manual addition in Microsoft Threat Modeling Tool 2016. The worksheet’s 58 entries belong to its example model. I selected two cases per STRIDE category. Priorities are qualitative judgements. Residual concerns assume the proposed controls work.

### STRIDE review by model entry

| Category and total | Case | Priority | Proposed control | Residual concern |
| :--- | :--- | :--- | :--- | :--- |
| Spoofing (6) | 1 | High | Require staff MFA | Session misuse |
| Spoofing | 59 | High | Verify database certificates | Trusted peer compromised |
| Tampering (13) | 48 | High | Encode displayed input | Uncovered display contexts |
| Tampering | 60 | High | Parameterise database queries | Excess write privileges |
| Repudiation (4) | 11 | Medium | Log VPN decisions centrally | Missing events |
| Repudiation | 35 | Medium | Record attendance changes | Shared sessions |
| Disclosure (2) | 65 | High | Restrict database reads | Excess rows |
| Disclosure | 66 | Medium | Check ownership and prevent caching | Stale responses |
| Denial of service (9) | 28 | High | Limit sign-in traffic | Legitimate demand spikes |
| Denial of service | 61 | Medium | Bound database connections | Slow recovery |
| Privilege escalation (32) | 32 | Medium | Verify request tokens | Compromised sessions |
| Privilege escalation | 43 | High | Require verified staff membership | Stale directory groups |

[Download this table as CSV](../Workshop-04-Threat-Modelling/evidence/observations.csv)

The export lists 12 entries awaiting investigation and 54 marked “Not Started”. No test results confirm these controls. A cached record crossing accounts would fail the proposed disclosure test.

### Two separate acceptance tests

For case 65, the application account should return attendance data and refuse a query outside its purpose. Case 66 needs a second check at the portal. A successful database permissions test can leave the response path vulnerable.

### Evidence and references

Canvas scenario diagram, saved threat entries and Microsoft Threat Modeling Tool export dated 12 November 2026.

- [Microsoft Learn. Getting started with the Threat Modeling Tool](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-getting-started)
- [OWASP. Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html)

[Back to contents](#contents)

## Week 05

**DREAD and intrusion detection   /   Withdrawal risk and detection errors**

[Report in Word](../Workshop-05-IDS/Report.docx) · [Workshop in Word](../Workshop-05-IDS/Workshop.docx) · [All 17 proposed controls](../Workshop-05-IDS/evidence/controls.csv) · [Full IDS experiment](../Workshop-05-IDS/experiment/README.md) · [Notebook](../Workshop-05-IDS/experiment/Review.ipynb)

> **Finding**  Two teller threats tied at 14 out of 15. In the separate intrusion detection exercise, the model with the fewest false alarms missed 12 more attacks than Extra Trees.
>
> **Decision**  Check teller requests first. I favour Random Forest for a small review team because it produced just five false alarms.

### What a debit can prove

I split the withdrawal into approval, ledger and cash delivery steps (Figure 1). A debit records an instruction. If the dispenser fails afterwards, I need one transaction reference across approval, debit and dispenser receipt to resolve a dispute. A retry on the agency reporting path must never trigger a second debit.

![My original teller model and the threat list in Microsoft Threat Modeling Tool.](../Workshop-05-IDS/evidence/withdrawal.png)

*Figure 1. My original teller model and the threat list in Microsoft Threat Modeling Tool.*

### Why the first split misled me

Logistic regression missed just two attacks in my saved test. A single group of 24,111 identical rows made that split unusual. The smurf class accounted for 83.15% of test traffic and 33.37% of training traffic. I repeated the comparison with five grouped folds. Deduplicating the data changed the macro F1 leader from Extra Trees to Random Forest.

### The price of a missed attack

Across all five folds, Extra Trees avoided 12 misses at the cost of 69 more false alarms than Random Forest. If these are the only costs and they add up linearly, Extra Trees wins when one miss costs more than 5.75 false alarms. The choice could reverse on current traffic. I would test on a recent capture before recommending either model.

### Withdrawal model and DREAD scores

I selected 17 of 36 threats across eight components, 12 flows and two boundaries. DREAD scores run from 1 to 3 for damage, reproducibility, exploitability, affected users and discoverability.

### Selected threats from the withdrawal model

| ID | Flow | Threat | D₁ | R | E | A | D₂ | Total |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 2 | F1 | Customer spoofing | 3 | 3 | 2 | 3 | 2 | 13 |
| 23 | F10 | Service spoofing | 3 | 2 | 2 | 3 | 2 | 12 |
| 3 | F1 | Teller input tampering | 3 | 3 | 2 | 3 | 3 | 14 |
| 25 | F10 | Transaction input tampering | 3 | 2 | 2 | 3 | 2 | 12 |
| 4 | F1 | Teller repudiation | 2 | 2 | 2 | 1 | 2 | 9 |
| 26 | F10 | Transaction repudiation | 2 | 2 | 2 | 2 | 2 | 10 |
| 5 | F1 | Request sniffing | 3 | 3 | 2 | 3 | 3 | 14 |
| 19 | F8 | Weak resource access | 3 | 2 | 2 | 3 | 2 | 12 |
| 6 | F1 | Teller process crash | 2 | 3 | 2 | 3 | 3 | 13 |
| 28 | F10 | Transaction interruption | 3 | 2 | 2 | 3 | 2 | 12 |
| 9 | F1 | Teller code execution | 3 | 2 | 2 | 3 | 2 | 12 |
| 10 | F1 | Execution-flow change | 3 | 2 | 2 | 3 | 2 | 12 |
| 16 | F7 | Ledger destination spoofing | 3 | 2 | 2 | 3 | 2 | 12 |
| 17 | F7 | Resource exhaustion | 3 | 2 | 2 | 3 | 2 | 12 |
| 18 | F8 | Ledger source spoofing | 3 | 2 | 2 | 3 | 2 | 12 |
| 21 | F9 | Dispenser repudiation | 2 | 2 | 2 | 2 | 2 | 10 |
| 22 | F9 | Dispense-flow interruption | 3 | 2 | 2 | 3 | 2 | 12 |

[Download this table as CSV](../Workshop-05-IDS/evidence/observations.csv)

![Agency reporting adds F13–F15. Authenticate the recipient and minimise disclosures.](../Workshop-05-IDS/evidence/reporting.png)

*Figure 2. Agency reporting adds F13–F15. Authenticate the recipient and minimise disclosures.*

High risk starts at 12, medium at 8. Cases 3 and 5 affect many accounts. Exploitability scores 2 because harm depends on a validation or transport failure. Check the approved amount and protect the request in transit.

[Read the proposed control for each model entry](../Workshop-05-IDS/evidence/controls.csv)

### The effect of repeated records

I sampled 62,516 KDD Cup 1999 records with replacement. I grouped identical labelled rows and fitted preprocessing inside each fold. I repeated all four models on the 22,463 distinct rows.

### Five-fold evaluation of the intrusion detectors

| Model | Sample macro F1 | Misses | False alarms | Unique macro F1 |
| :--- | :--- | :--- | :--- | :--- |
| Decision tree | 0.6467 ± 0.0478 | 45 | 83 | 0.6498 |
| Random forest | 0.6745 ± 0.0456 | 29 | 5 | 0.6927 |
| Extra trees | 0.6902 ± 0.0544 | 17 | 74 | 0.6859 |
| Logistic regression | 0.6379 ± 0.0606 | 26 | 315 | 0.6030 |

[Download this table as CSV](../Workshop-05-IDS/evidence/assessment.csv)

Macro F1 averages five folds across 19 labels. The spread is one standard deviation. Misses count attacks classified as normal. False alarms count the reverse. Both are totals. Removing repeats changed class proportions, partitions and the ranking. Some folds lacked rare classes.

![Original tree, top 20 features by impurity reduction.](../Workshop-05-IDS/evidence/importance.png)

*Figure 3. Original tree, top 20 features by impurity reduction.*

Destination bytes ranked first in this tree. I would check stability on recent traffic before using this historical pattern to guide monitoring.

[See the training settings, original predictions, class counts and 40 verification results](../Workshop-05-IDS/experiment/README.md).

### Evidence and references

My teller model, DREAD worksheet, original confusion matrices and 40 repeated fits on KDD Cup 1999.

- [UCI. KDD Cup 1999 data](https://archive.ics.uci.edu/dataset/130/kdd)
- [University of New Brunswick. Duplicate records in KDD](https://www.unb.ca/cic/datasets/nsl.html)
- [scikit-learn. StratifiedGroupKFold](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedGroupKFold.html)

[Back to contents](#contents)

## Week 06

**Onion services and attribution   /   Onion services and the LockBit claim**

[Report in Word](../Workshop-06-Dark-Web/Report.docx) · [Workshop in Word](../Workshop-06-Dark-Web/Workshop.docx) · [My three board slides](../Presentation/Board-briefing.pdf)

> **Finding**  The simulated demand threatened to publish customer records. The sender’s claimed LockBit affiliation and possession of the data both remained unverified.
>
> **Decision**  Treat the potential impact as serious. Preserve records now and withhold attribution pending independent evidence.

### Limits of service authentication

I traced the connection in Figure 2 to see what the client learns. The introduction point forwards the request. The service joins the rendezvous relay, which returns the handshake response to the client in RENDEZVOUS2. A successful handshake authenticates the service at the chosen address. A convincing imitation at a different address can pass its own check. Neither result establishes who wrote a demand. Traffic patterns can narrow an investigation, and a personal sign-in can reveal identity even when the network conceals a location.

### Competing explanations

The classroom case describes LockBit affiliates using stolen logins or phishing, copying records and encrypting files. International authorities disrupted key infrastructure in February 2024 during Operation Cronos. An affiliate and an impersonator could both invoke the same name. Even a genuine ransom message leaves the extent of data loss open.

### A decision before attribution

I drafted the opening, business impact and decision slides (Figure 1). Separating those three questions kept the response proportionate. The security lead can investigate possible transfers while operations staff check which services isolation might interrupt. Credible evidence of data movement or an imminent outage warrants an earlier board update.

![My closing slide for the simulated briefing. It asks for an owner and a deadline.](../Workshop-06-Dark-Web/evidence/decision.png)

*Figure 1. My closing slide for the simulated briefing. It asks for an owner and a deadline.*

### Evidence thresholds for the board briefing

I compared my protocol diagram with the group’s eight-slide plan. I marked each statement as a scenario fact, an inference or an open question, then identified who could resolve it.

![My revised sequence diagram, simplified from the Tor specification. The rendezvous relay forwards the service response in step 6.](../Workshop-06-Dark-Web/evidence/rendezvous.png)

*Figure 2. My revised sequence diagram, simplified from the Tor specification. The rendezvous relay forwards the service response in step 6.*

### Assessing the sender’s claims

| Evidence | Assessment | Follow-up |
| :--- | :--- | :--- |
| Extortion demand | Threat made in the scenario | Preserve the message. |
| Claim of stolen records | Copying remains unverified | Review transfer records. |
| Timing similarity | Possible link between flows | Seek independent corroboration. |
| Interrupted access | Availability issue | Check dependencies and duration. |

[Download this table as CSV](../Workshop-06-Dark-Web/evidence/observations.csv)

### Planned contributions

| Slides | Responsibility | Purpose |
| :--- | :--- | :--- |
| 1–2 | My opening | Demand and conditional impact |
| 3–4 | Case reviewer | Reported behaviour and checks |
| 5 | Modelling lead | Customer data flows |
| 6–7 | Response lead | Owners and escalation triggers |
| 8 | My recommendation | Appoint a lead and request an update |

[Download this table as CSV](../Workshop-06-Dark-Web/evidence/assessment.csv)

The plan allocated four of the fifteen minutes to my contribution. The board would receive an update within 24 hours. This was a planning exercise with no live site observations.

### What the client verifies

A v3 address encodes an identity key, checksum and version. The client checks the signed descriptor before using an introduction point. The two circuits meet at the rendezvous relay. I would compare the complete address against a trusted copy before relying on the service identity.

### Evidence and references

My onion service diagram, draft board briefing and classroom material on LockBit. The financial institution scenario is fictional.

- [Tor Project. Onion service protocol, section 4](https://github.com/torproject/torspec/blob/main/rend-spec-v3.txt)
- [MITRE ATT&CK. LockBit](https://attack.mitre.org/software/S1202/)
- [National Crime Agency. International disruption of LockBit, February 2024](https://www.nationalcrimeagency.gov.uk/news/nca-leads-international-investigation-targeting-worlds-most-harmful-ransomware-group)

[Back to contents](#contents)

## Week 07

**Wazuh on Windows   /   Windows alert volume and patch priority**

[Report in Word](../Workshop-07-Wazuh-Deployment/Report.docx) · [Workshop in Word](../Workshop-07-Wazuh-Deployment/Workshop.docx) · [All 32 critical findings](../Workshop-07-Wazuh-Deployment/evidence/inventory.csv) · [Medium alert totals](../Workshop-07-Wazuh-Deployment/evidence/medium-alerts.csv) · [Inventory by severity](../Workshop-07-Wazuh-Deployment/evidence/inventory-counts.csv) · [Configuration checks](../Workshop-07-Wazuh-Deployment/evidence/configuration.csv)

> **Finding**  The Windows guest produced only 1,121 of 7,565 alerts but accounted for all 32 critical vulnerability findings.
>
> **Decision**  Review the guest first. Confirm which affected components are in use before scheduling an update.

### Checking the deployment

My second installation on the host replaced its existing registration. Installing inside the VMware guest gave me two active endpoints on Wazuh 4.14.10. Figure 1 shows their distinct Windows 11 Pro builds. The 24-hour query ended at 16:59:14 UTC, yet the first match appeared at 16:09:33 that day. I cannot infer what happened during the earlier hours.

![The endpoint list shows the host above the guest, each with a different Windows 11 Pro build.](../Workshop-07-Wazuh-Deployment/evidence/windows-builds.png)

*Figure 1. The endpoint list shows the host above the guest, each with a different Windows 11 Pro build.*

### Where the volume came from

I traced 5,955 host alerts to process creation. Each exported row paired Windows Security Auditing event 4688 with Wazuh rule 67027. The export identifies the source but leaves the audit policy settings unknown. On the guest, 704 configuration alerts arrived in about eleven seconds. Those 704 events under rule 19007 account for 88% of all 800 medium alerts. I would group them by check and scan time before allocating reviews.

### Checking applicability

The host still had 20 high inventory findings (Figure 2). Its 27% configuration score came from an Enterprise benchmark applied to Pro (Figure 3). I would check each control’s relevance before changing a setting. On the guest, all 32 critical findings shared a version condition. I found no evidence of exploitation in the export. I would start with the components in active use, then compare the 32 identifiers with a fresh scan after an approved update.

![Host inventory with zero critical and 20 high findings.](../Workshop-07-Wazuh-Deployment/evidence/host-inventory.png)

*Figure 2. Host inventory with zero critical and 20 high findings.*

![Host configuration assessment and empty recent file event list.](../Workshop-07-Wazuh-Deployment/evidence/policy-check.png)

*Figure 3. Host configuration assessment and empty recent file event list.*

### Endpoint counts and critical inventory

I grouped alerts by endpoint and rule level, retaining repeat events. I counted distinct critical CVEs separately. The guest build fell below the scanner threshold of 10.0.26300.9711.

### Alert counts by Wazuh rule level

| Measure | Host | Guest |
| :--- | :--- | :--- |
| Low (0–6) | 6,359 | 406 |
| Medium (7–11) | 85 | 715 |
| High (12–14) | 0 | 0 |
| Critical (15+) | 0 | 0 |
| All alerts | 6,444 | 1,121 |
| Critical inventory findings | 0 | 32 |

[Download this table as CSV](../Workshop-07-Wazuh-Deployment/evidence/observations.csv)

### Ten guest findings tied at the highest recorded score

| Local CVE record | Component | CVSS 3.1 |
| :--- | :--- | :--- |
| CVE-2026-69634 | iSCSI | 9.8 |
| CVE-2026-69639 | libarchive | 9.8 |
| CVE-2026-69883 | iSCSI | 9.8 |
| CVE-2026-69886 | Imaging Component | 9.8 |
| CVE-2026-70024 | IIS | 9.8 |
| CVE-2026-70147 | PostScript driver | 9.8 |
| CVE-2026-70153 | PostScript driver | 9.8 |
| CVE-2026-70157 | System Information Console | 9.8 |
| CVE-2026-83869 | DNS Server | 9.8 |
| CVE-2026-83888 | CD-ROM driver | 9.8 |

[Download this table as CSV](../Workshop-07-Wazuh-Deployment/evidence/assessment.csv)

Thirty records scored 9.8 and two scored 9.0. I broke ties by ascending CVE number. The local inventory contains no verified update number. Confirm applicability with the vendor and compare the next inventory after patching.

### Evidence and references

Local Wazuh dashboard captures, Windows agent summaries, alert export and critical vulnerability inventory, 17 December 2026.

- [Wazuh. Vulnerability detection](https://documentation.wazuh.com/current/user-manual/capabilities/vulnerability-detection/how-it-works.html)
- [Wazuh. Security configuration assessment](https://documentation.wazuh.com/current/user-manual/capabilities/sec-config-assessment/index.html)

[Back to contents](#contents)

## Week 08

**SSH monitoring   /   SSH collection gaps and conflicting clocks**

[Report in Word](../Workshop-08-Wazuh-Detection/Report.docx) · [Workshop in Word](../Workshop-08-Wazuh-Detection/Workshop.docx)

> **Finding**  Wazuh recorded all six SSH logins after journal collection began. Three earlier successes explain the gap with Ubuntu.
>
> **Decision**  The observed logins fit routine administration. Check clock histories before using these alerts to measure detection speed.

### Checking the source

I compared the Ubuntu journal and Wazuh export from 17:48 to 18:03 UTC. The journal contained nine successes. The six dashboard hits showed successful authentication (Figure 1). The final login came from my Windows virtual adapter. VMware Tools and the DHCP lease placed Kali elsewhere. Blocking the recorded source would have interrupted my own access.

![The six filtered events show successful SSH authentication under rule 5715.](../Workshop-08-Wazuh-Detection/evidence/ssh-success.png)

*Figure 1. The six filtered events show successful SSH authentication under rule 5715.*

### Testing the timing explanation

The third login preceded collector startup by six seconds (Figure 2). The next six spanned 112 seconds in Ubuntu but only 5.299 seconds in Wazuh (Figure 4). A constant clock offset preserves elapsed time. Batch processing might compress the alert times, but on synchronised clocks it cannot explain an alert apparently arriving 47.640 seconds before its source event. A clock adjustment in a virtual machine remains possible.

![The Ubuntu journal marks the start of collection at 17:59:24 UTC.](../Workshop-08-Wazuh-Detection/evidence/collector-start.png)

*Figure 2. The Ubuntu journal marks the start of collection at 17:59:24 UTC.*

![Elapsed time from each system’s first record. The six alerts cluster within 5.299 seconds.](../Workshop-08-Wazuh-Detection/evidence/elapsed.png)

*Figure 4. Elapsed time from each system’s first record. The six alerts cluster within 5.299 seconds.*

### Separating the offline test

The journal showed no failed passwords. In a separate synthetic test, rule 5760 classified failures as password guessing. Only one test series produced rule 5763 for brute force (Figure 3). That result tells me how the rules classified the test records. It gives me no evidence of a live attack.

![The offline test output shows one aggregate classification across two synthetic series.](../Workshop-08-Wazuh-Detection/evidence/offline-results.png)

*Figure 3. The offline test output shows one aggregate classification across two synthetic series.*

### Six matched logins across two clocks

I matched journal entries to exported events by the original log time, process and source port. I subtracted each journal time from its alert timestamp. Negative values indicate an earlier alert clock reading.

### Matched events on 17 December 2026

| Journal UTC | Alert UTC | Difference (s) |
| :--- | :--- | :--- |
| 17:59:48 | 18:00:47.061 | +59.061 |
| 18:00:01 | 18:00:47.962 | +46.962 |
| 18:00:41 | 18:00:48.238 | +7.238 |
| 18:01:02 | 18:00:48.376 | −13.624 |
| 18:01:21 | 18:00:50.839 | −30.161 |
| 18:01:40 | 18:00:52.360 | −47.640 |

[Download this table as CSV](../Workshop-08-Wazuh-Detection/evidence/observations.csv)

### Observed and synthetic evidence

| Source | Result | Interpretation |
| :--- | :--- | :--- |
| Live journal | Nine successes | Three before collection |
| Live dashboard | Six rule 5715 matches | Valid Accounts and Remote Services |
| Offline samples | Two sets of nine entries | One aggregate brute-force alert |

[Download this table as CSV](../Workshop-08-Wazuh-Detection/evidence/assessment.csv)

The journal records whole seconds. The displayed differences retain the export’s precision, so they cannot establish millisecond latency. The saved material lacks time synchronisation status. The next check is to compare guest and manager clock histories with collector activity, then repeat a benign login after synchronisation.

### Evidence and references

Ubuntu journal, Wazuh event export, virtual network records and a separate offline rule test, 17 December 2026.

- [Wazuh 4.14.10. SSH rule definitions](https://github.com/wazuh/wazuh/blob/v4.14.10/ruleset/rules/0095-sshd_rules.xml)
- [Wazuh. Testing decoders and rules](https://documentation.wazuh.com/4.14/user-manual/ruleset/testing.html)
- [MITRE ATT&CK. Brute Force](https://attack.mitre.org/techniques/T1110/)

[Back to contents](#contents)

## Week 09

**MISP deployment   /   MISP readiness and event visibility**

[Report in Word](../Workshop-09-MISP-Setup/Report.docx) · [Workshop in Word](../Workshop-09-MISP-Setup/Workshop.docx)

> **Finding**  After a failed startup check, all five MISP services reported healthy. The five sharing labels I enabled left access across organisations unverified.
>
> **Decision**  Keep sensitive reports out of the lab until an ordinary user in a second organisation fails to retrieve a restricted test event.

### The failed startup check

Docker ran its test container on Ubuntu Server 24.04 in VMware. I used this local instance in place of Azure. My notes record that the modules service failed its initial health check. By the next inspection it was healthy. I retried the web service using the original images. Figure 1 shows the result. That success makes a persistent image fault less likely. The original failure log is missing, so I cannot distinguish slow initialisation from a temporary dependency failure.

![All five services report healthy after the retry.](../Workshop-09-MISP-Setup/evidence/service-health.png)

*Figure 1. All five services report healthy after the retry.*

### The limit of a successful sign-in

I changed the default administrator password, restricted the tunnel to the local machine and checked the ordinary User role in MISP 3.0.1. Figure 2 shows the available markings. Selecting a handling label gave me no evidence of what another organisation could read. For example, a client at risk could receive a necessary warning under TLP:AMBER. Under TLP:AMBER+STRICT, I would first need permission to share outside my organisation.

![The local selector shows the five enabled TLP markings.](../Workshop-09-MISP-Setup/evidence/tag-selection.png)

*Figure 2. The local selector shows the five enabled TLP markings.*

### Proposed access test

A repeatable API check could compare the same harmless event from two ordinary accounts. The owner should see it. The second organisation should see neither a listing nor the event itself. I have yet to run this test. If both requests failed, I could be looking at a broken account. The owner’s successful request is therefore a necessary control.

### Service checks and handling rules

I compared the status capture with the application response and database counts. I then checked which Traffic Light Protocol markings appeared in the tag selector and matched their intended audiences to FIRST guidance.

### Observed deployment results

| Evidence | Result | Scope |
| :--- | :--- | :--- |
| Container status | 5 healthy | After retry only |
| Sign-in page | HTTP 200 | Page reachable |
| Database | 148 galaxies | Context for events |
| Database | 185 taxonomies | Classification vocabularies |
| TLP selector | 5 of 8 entries | Enabled markings |

[Download this table as CSV](../Workshop-09-MISP-Setup/evidence/observations.csv)

### Audience permitted by each active marking

| Marking | Permitted audience |
| :--- | :--- |
| TLP:RED | Original individual recipients only |
| TLP:AMBER+STRICT | People who need the information within the recipient’s organisation |
| TLP:AMBER | The organisation and its clients on a protective need-to-know basis |
| TLP:GREEN | The relevant community through private channels |
| TLP:CLEAR | Anyone, subject to copyright rules |

[Download this table as CSV](../Workshop-09-MISP-Setup/evidence/assessment.csv)

Before extending access beyond this lab, I recommend verifying TLS certificate validation and restoring a protected backup into an isolated instance. Both checks remain outstanding.

### Evidence and references

Local Docker status output, MISP user view, database counts and tag selector.

- [MISP Project. Docker deployment](https://github.com/MISP/misp-docker)
- [MISP Project. Taxonomies](https://github.com/MISP/misp-taxonomies)
- [FIRST. Traffic Light Protocol 2.0](https://www.first.org/tlp/)

[Back to contents](#contents)

## Week 10

**MISP correlation   /   MISP correlation and campaign attribution**

[Report in Word](../Workshop-10-MISP-Intelligence/Report.docx) · [Workshop in Word](../Workshop-10-MISP-Intelligence/Workshop.docx)

> **Finding**  MISP linked Formbook and AgentTesla through a Windows executable format. That single match gives me low confidence in a common campaign.
>
> **Decision**  Keep the cases separate and ask for independent delivery evidence before merging them.

### A common file type

My four unpublished events contained 38 attributes (Figure 1). Opening the correlation panel revealed one shared value, application/x-dosexec (Figures 2 and 3). The two files had different SHA-256 values, and the Formbook record described a decoded file. A file format can match across unrelated software. Different files can also appear in one campaign.

![The dashboard records four events, 38 attributes and four objects.](../Workshop-10-MISP-Intelligence/evidence/event-counts.png)

*Figure 1. The dashboard records four events, 38 attributes and four objects.*

![One event and one attribute appear in the correlation panel.](../Workshop-10-MISP-Intelligence/evidence/correlation.png)

*Figure 2. One event and one attribute appear in the correlation panel.*

![The matching field is the MIME type of a Windows executable.](../Workshop-10-MISP-Intelligence/evidence/shared-format.png)

*Figure 3. The matching field is the MIME type of a Windows executable.*

### An attribution test

Using the Diamond Model, I could describe a capability in each record. I found no shared infrastructure, victim or adversary in the correlation. I discounted the MIME match during triage. I left MISP’s settings unchanged, so the evidence cannot establish how an exclusion would affect other cases. For Mirai the recorded digest belongs to the unpacked file. The packed parent would need a separate comparison.

### Source and detection decisions

A format check could not resolve a spelling discrepancy in the fake installer case. I checked the hostname against Cyble’s September 2023 report and removed the extra letter from my record. I left detection off for both historical network indicators. If the domain appeared in current DNS logs, I would check for a matching installer process on that device before recommending a block. The eight ATT&CK labels describe the reported Cobalt Strike incident. I saw no evidence of local execution. A proposed STIX 2.1 export should preserve the source and the distinction between reported and observed behaviour.

### Checking the four imported events

I compared the private event list with the local API results, counting each file field once and recording separate attributes alongside it.

### Dashboard reconciliation

| Case | Fields + separate | Review finding |
| :--- | :--- | :--- |
| Fake installer / Cobalt Strike | 4 + 3 = 7 | One extra letter corrected |
| AgentTesla | 9 + 1 = 10 | Payment-themed executable |
| Formbook | 10 + 1 = 11 | Decoded executable |
| Mirai | 9 + 1 = 10 | Unpacked file, telfhash discrepancy |
| Total | 32 + 6 = 38 | Dashboard count matched |

[Download this table as CSV](../Workshop-10-MISP-Intelligence/evidence/observations.csv)

### ATT&CK entries recorded on the installer event

| Technique | Recorded label |
| :--- | :--- |
| T1566 | Phishing |
| T1036 | Masquerading |
| T1204 | User Execution |
| T1059 | Command and Scripting Interpreter |
| T1059.001 | PowerShell |
| T1202 | Indirect Command Execution |
| T1140 | Deobfuscate/Decode Files or Information |
| T1095 | Non-Application Layer Protocol |

[Download this table as CSV](../Workshop-10-MISP-Intelligence/evidence/assessment.csv)

The count reconciled despite a Mirai field mismatch. I recommend withholding that value from alerts pending review. PowerShell is a sub-technique of the interpreter entry, so eight labels do not imply eight distinct actions.

### Evidence and references

Local MISP dashboard, correlation panel, event comparison log and published incident metadata.

- [MISP Project. Data models](https://www.misp-project.org/datamodels/)
- [MISP Project. Galaxy clusters](https://github.com/MISP/misp-galaxy)
- [Caltagirone, Pendergast and Betz (2013). The Diamond Model of Intrusion Analysis](https://www.semanticscholar.org/paper/The-Diamond-Model-of-Intrusion-Analysis-Caltagirone-Pendergast/6ca4981f4f0c31f8af717d387fc9a1691be81353)
- [Cyble (2023). Cobalt Strike and the fake Sophos site](https://cyble.com/blog/covert-delivery-of-cobalt-strike-beacon-via-sophos-phishing-website/)
- [OASIS. STIX and TAXII](https://oasis-open.github.io/cti-documentation/)

[Back to contents](#contents)

## Week 11

**MISP review and sharing   /   MISP record counts and release criteria**

[Report in Word](../Workshop-11-MISP-Analysis/Report.docx) · [Workshop in Word](../Workshop-11-MISP-Analysis/Workshop.docx) · [Redacted JSON preview](../Workshop-11-MISP-Analysis/evidence/preview.json)

> **Finding**  The seven-day display showed 38 attributes while the daily view showed 69. The event records account for all 31 additions.
>
> **Decision**  Avoid a duplicate import. Hold external release until the receiving team confirms its purpose and review date.

### The dashboard discrepancy

With identical filters and a common end time, the weekly count should equal or exceed the daily count. Figures 1 and 2 show separate captures. A stale widget could explain the difference, but I lack a simultaneous refresh with identical filters. I used the underlying event totals to check completeness.

![The seven-day view retained four events and 38 attributes.](../Workshop-11-MISP-Analysis/evidence/weekly-counts.png)

*Figure 1. The seven-day view retained four events and 38 attributes.*

![The daily view showed seven events and 69 attributes.](../Workshop-11-MISP-Analysis/evidence/daily-counts.png)

*Figure 2. The daily view showed seven events and 69 attributes.*

### A local API check

I created three events manually and used the local MISP API to add file objects, Malpedia clusters and source links and check the saved values. The three SHA-256 values matched the original records. The only field differences involved letter case in TLSH. The family labels came from MalwareBazaar. I handled no samples.

### Conditions for sharing

Figure 3 shows organisation-only access alongside TLP:CLEAR. I prepared a local JSON preview and sent nothing. My proposed recipient is a partner security operations team. I have high confidence in the transcription and lower confidence in the reported family labels. I propose a 30-day review period, then expiry unless fresh evidence supports renewal. I would use STIX 2.1 to describe the evidence and TAXII over HTTPS for an approved exchange with a verified recipient. I would ask the recipient for the matching file type and execution evidence without including user identities.

![The event’s distribution setting limits visibility despite TLP:CLEAR.](../Workshop-11-MISP-Analysis/evidence/distribution.png)

*Figure 3. The event’s distribution setting limits visibility despite TLP:CLEAR.*

### File evidence and a limited sharing preview

I extended Week 10 using the same worksheet. I counted the fields and source references on each new event. I then compared the sum with the original four records and inspected the local preview.

### Three additions to the existing data

| Reported family | Fields + source | Evidence still needed |
| :--- | :--- | :--- |
| LummaStealer | 10 + 1 = 11 | Executable process start |
| AsyncRAT | 9 + 1 = 10 | Archive extraction and execution |
| RemcosRAT | 9 + 1 = 10 | Script host and child processes |
| New records | 28 + 3 = 31 | 38 earlier + 31 new = 69 |

[Download this table as CSV](../Workshop-11-MISP-Analysis/evidence/observations.csv)

### Release review

| Check | Recorded outcome |
| :--- | :--- |
| Local preview | 3 records with 5 fields each |
| Public copy | File digests and source locations withheld |
| Distribution | All three remained unpublished |
| Transfer | No external delivery |

[Download this table as CSV](../Workshop-11-MISP-Analysis/evidence/assessment.csv)

A matching ZIP at a mail gateway cannot establish execution. In the Pyramid of Pain, exact file matches are easy to lose when content changes. Following the extraction and process history gives the recipient a second way to investigate.

### Why the archive needs a different check

I enabled detection on the archive digest. Renaming the ZIP can leave that value intact, while repacking can change it. I would distinguish a gateway match from extraction on a device and check the extracted files against process records.

The preview has one row per event with the file digest, type, reported signature, source and handling label. I removed digests and source locations from the public copy. A recipient would need the approved original to check a match.

### Evidence and references

Two local dashboard captures, MISP API comparison results and an unpublished JSON preview.

- [MISP Project. Data models](https://www.misp-project.org/datamodels/)
- [FIRST. Traffic Light Protocol 2.0](https://www.first.org/tlp/)
- [Bianco (2013). The Pyramid of Pain](https://detect-respond.blogspot.com/2013/03/the-pyramid-of-pain.html)
- [OASIS. STIX and TAXII](https://oasis-open.github.io/cti-documentation/)

[Back to contents](#contents)
