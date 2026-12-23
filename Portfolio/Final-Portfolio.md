# Cyber Threat Intelligence

**6CS031 · Practical portfolio · Public edition**  
[Workshop index](../README.md) · [Word edition](Final-Portfolio.docx) · [PDF](Final-Portfolio.pdf) · [Board briefing](../Presentation/Board-briefing.pdf)

[W01](#week-01) · [W02](#week-02) · [W03](#week-03) · [W04](#week-04) · [W05](#week-05) · [W06](#week-06) · [W07](#week-07) · [W08](#week-08) · [W09](#week-09) · [W10](#week-10) · [W11](#week-11)

## Week 01

**Shodan** · [Open this week](../Workshop-01-Shodan/README.md)

### Three dates on one host page

[Report in Word](../Workshop-01-Shodan/Report.docx) · [Workshop in Word](../Workshop-01-Shodan/Workshop.docx) · [Observations in CSV](../Workshop-01-Shodan/evidence/observations.csv)

On 16 November 2026 I opened a Shodan host record and nearly gave the FTP response the wrong date. The summary said 12 November. The response itself came from 11 November. For an administrator asking when that particular service was last visible, I needed the response date.

![Age at review • calendar days. Host summary 4, FTP reply 5, Database entry 18.](../Workshop-01-Shodan/evidence/comparison.svg)

#### A warning worth checking

The database search result contained the phrase “Authentication partially enabled”. My notes also recorded MongoDB 8.0.11, although the saved search image did not show a version. When I checked again in November the entry still carried the 29 October date. Counting that visit as independent evidence would have overstated how recently anyone had observed the service.

The FTP reply recorded a rejected login. It left anonymous access unresolved. I used only the indexed observations and made no connection to either host.

#### What I would ask the owner

I would check which database roles can read which records and compare the approved clients with the current network rules. For FTP my first question would be whether anyone still depends on the service. An old search result is enough to start that conversation. Only the owner can confirm what is exposed today.

#### How old was each service observation?

I compared the counts in my October search notes with the timestamps on two saved Shodan records. I measured age in calendar days at the November review, using the observation date beside each service response.

| Evidence | Recorded result | Interpretation |
| :--- | :--- | :--- |
| Apache search | 14,762,573 matches | Several records can describe one machine. |
| With two filters | 161,213 matches | The second search retained 1.09% of the initial count. |
| Host summary | 4 days old | The summary reflects the latest observation for the host. |
| File transfer response | 5 days old | Using the host date would make this response appear one day newer. |
| Database entry | 18 days old | The later review still displayed the October observation. |

Both search conditions changed together, so I could not isolate their individual effects. For the database, I would ask the owner for current access rules. The older warning alone could not tell me whether anyone had read a record.

#### Sources and scope

Search notes from 29 October and saved host observations reviewed on 16 November 2026.

- [Shodan • What is Shodan?](https://help.shodan.io/the-basics/what-is-shodan)
- [Shodan • Search query fundamentals](https://help.shodan.io/the-basics/search-query-fundamentals)

[Back to contents](#cyber-threat-intelligence)

---

## Week 02

**Maltego** · [Open this week](../Workshop-02-Maltego/README.md)

### Who drew the connection?

[Report in Word](../Workshop-02-Maltego/Report.docx) · [Workshop in Word](../Workshop-02-Maltego/Workshop.docx) · [Observations in CSV](../Workshop-02-Maltego/evidence/observations.csv)

My first Maltego graph seemed to connect two performers with the same city. Opening the saved GraphML changed my reading of it. One path went through an agency. I could establish where the agency had an office. The graph gave me no basis for placing either person’s home there.

![Discovery graph • seven links. Transform results 2, Added by hand 5.](../Workshop-02-Maltego/evidence/comparison.svg)

#### Which results survived review?

The two name searches suggested 17 articles for one person and two for the other. I retained one per person after comparing their professional profiles. In the company graph, all 24 search links started at the organisation. I could verify the founder names against its history, but I had used that very page to draw the links.

The saved image also predates the company search. That matters when someone wants to know which automatic searches I actually completed. I could not substantiate the separate enrichment steps from the image.

#### What an archive count misses

The archive listed 165 captures. Maltego returned 24 snapshots, and connection warnings and HTTP 425 responses prevented me from verifying the historical contact details. Next time I would log which captures opened successfully before comparing years. A failed retrieval can look remarkably like a change to a website.

#### Which links came from Maltego?

I counted links in four saved GraphML files and separated the relationships that Maltego returned from those I added after reviewing public sources. The two footprint graphs are different views of the same investigation.

| Graph and node count | Automated links | Manual links |
| :--- | :--- | :--- |
| Discovery, 9 nodes | 2 | 5 |
| Full footprint, 37 nodes | 30 | 5 |
| Presentation view, 13 nodes | 7 | 4 |
| Organisation, 33 nodes | 24 | 10 |

I retained two of the 24 archive snapshots in the presentation view. The full file preserves the other 22. I also checked four founder labels against the company history. Because I used that page to draw the links, agreement checks transcription. Independent confirmation would require another source.

#### Sources and scope

Four local Maltego graph exports and a session log from 12 November 2026. Personal identifiers and contact details are omitted.

- [Funicular Films • Company history](https://funicularfilms.com/about-us/)
- [Maltego • Product documentation](https://docs.maltego.com/)

[Back to contents](#cyber-threat-intelligence)

---

## Week 03

**ANY.RUN and VirusTotal** · [Open this week](../Workshop-03-ANYRUN/README.md)

### Did a message leave the machine?

[Report in Word](../Workshop-03-ANYRUN/Report.docx) · [Workshop in Word](../Workshop-03-ANYRUN/Workshop.docx) · [Observations in CSV](../Workshop-03-ANYRUN/evidence/observations.csv)

In the Agent Tesla recording I followed a child process back to the parent that also created four temporary files. The registry reads supported an ATT&CK mapping to Query Registry (T1012). I could see why the credential alerts warranted investigation, but the recording did not establish which secret, if any, the process obtained.

![Indicators in the review. CSV records 16, Manual register 17.](../Workshop-03-ANYRUN/evidence/comparison.svg)

#### Where the mail evidence stops

The transcript showed a server greeting and a STARTTLS request. I kept the mail protocol mapping tentative. To decide whether data left the machine I would match the process timeline against the mail server’s acceptance and delivery records. The location of a mail server tells me little about who operated the sample.

#### Keeping runs separate

My search between 16 May and 12 November 2026 found no public ANY.RUN analysis for the other two assigned files. I used VirusTotal reports for those comparisons. Combining their observations into a single timeline would imply that events from separate environments happened together. The labels included DcRAT for the first file and Gulpix or Sfuzuan for the second.

The engine votes helped me prioritise review. For the second file I would look for evidence that either reported service started after a restart. That would carry more weight than seeing a shared resolver in the indicator list. In a separate AsyncRAT case, I would check the scheduled task history before treating the network alert as proof of exploitation.

#### What the sandbox records established

I separated observations from a single 58-second sandbox session from two file reports that aggregate multiple runs. For each source I recorded which conclusion would need additional evidence.

| Evidence source | Observation | Remaining question |
| :--- | :--- | :--- |
| Process history | Four temporary files and a child process | Which activity belonged to the child? |
| Mail transcript | A greeting and a request for encryption | Did the server accept a message? |
| First file report | 65 of 72 engines flagged the file | Did the reported input capture succeed? |
| Second file report | 61 of 71 engines flagged the file | Did either of the two services start after a restart? |
| Manual register | 17 indicators and eight technique mappings | Why did the CSV contain only 16 entries? |

I traced the extra entry to a shared resolver in the second report. Its presence has limited value without corroboration. Neither assigned file had a public ANY.RUN analysis in the original search window, so I used VirusTotal for the two comparisons and kept their observations separate from the recorded session.

#### Sources and scope

ANY.RUN session notes, two VirusTotal file reports and my manual indicator register. Sample links, destinations and authentication data are withheld.

- [MITRE ATT&CK • Query Registry](https://attack.mitre.org/techniques/T1012/)
- [MITRE ATT&CK • Mail protocols](https://attack.mitre.org/techniques/T1071/003/)

[Back to contents](#cyber-threat-intelligence)

---

## Week 04

**STRIDE and Microsoft TMT** · [Open this week](../Workshop-04-Threat-Modelling/README.md)

### Whose attendance record came back?

[Report in Word](../Workshop-04-Threat-Modelling/Report.docx) · [Workshop in Word](../Workshop-04-Threat-Modelling/Workshop.docx) · [Observations in CSV](../Workshop-04-Threat-Modelling/evidence/observations.csv)

I traced a student’s request from the Canvas portal through the attendance application to SQL and back. The model contained only two information disclosure cases alongside 32 potential privilege escalations. The smaller category raised the question I wanted to test first.

![Threats in my model. Awaiting investigation 12, Not started 54.](../Workshop-04-Threat-Modelling/evidence/comparison.svg)

#### Two different permissions

For threat 65 I would check whether the application can query only the tables it needs. A perfectly legitimate query could still return rows for several students. I added threat 66 to capture what could happen when the portal chooses which record to display.

The tool marked the interaction as deleted. The saved flow identifier and endpoints still matched the response. I would reopen the diagram and confirm the association before exporting the review again. The export also predates my updated note on staff VPN authorisation.

#### A test with a clear failure condition

I would give two test accounts different attendance histories, switch accounts and inspect both the returned data and the cached view. If either showed the first student’s details to the second, I would keep the case open. The twelve proposed controls in this model still need testing.

#### Reconciling the attendance threat model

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

![My model shows 66 threats. The selected attendance response has a missing interaction link.](../Workshop-04-Threat-Modelling/evidence/interaction.png)

*My model shows 66 threats. The selected attendance response has a missing interaction link.*

#### Sources and scope

My attendance portal diagram, threat list and exported model report from 12 November 2026. The model describes a scenario.

- [Microsoft Learn • Threat Modeling Tool](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-getting-started)

[Back to contents](#cyber-threat-intelligence)

---

## Week 05

**DREAD and intrusion detection** · [Open this week](../Workshop-05-IDS/README.md)

### Which errors would I accept?

[Report in Word](../Workshop-05-IDS/Report.docx) · [Workshop in Word](../Workshop-05-IDS/Workshop.docx) · [Observations in CSV](../Workshop-05-IDS/evidence/observations.csv) · [Reproduce the comparison](../Workshop-05-IDS/experiment/README.md)

A customer disputes a debit and says the machine dispensed nothing. In my teller model I would match the approval and ledger entry to the dispenser’s response on flow F10. A missing receipt would trigger reconciliation. Repeating the request with the same transaction ID should never release cash twice.

![Errors on 28,996 held-out records. Decision tree 20, Random forest 9, Extra trees 24, Logistic regression 80.](../Workshop-05-IDS/evidence/comparison.svg)

#### When the headline result changes

In the separate intrusion detection exercise I drew 62,516 rows with replacement from the ten percent KDD Cup 1999 file. I kept identical labelled records together and used the first grouped split. The resulting test set held 28,996 rows. I fitted the transformations on the training partition.

The random forest made the fewest mistakes. The decision tree caught all three nmap examples and the forest caught two. The tree also led narrowly on macro F1. Its feature plot shows how heavily the fitted tree relied on destination bytes.

#### The hardest result to interpret

All four models missed the only buffer_overflow example. Other labels had no test cases and contributed zero to the macro average. A missed case tells me a model failed once. An absent class tells me I have yet to test it. I would repeat the grouped evaluation and check recent traffic before recommending a model. In a repeat run the logistic model again made 80 errors, with macro F1 of 0.5620 against the original 0.5664. I kept both runs separate.

#### Withdrawal risk and detection errors

I reviewed 17 of 36 threats in my withdrawal model. Input tampering and interception each scored 14 out of 15 under DREAD. For a disputed debit, I would reconcile the ledger entry with the dispenser receipt. Separately, I compared four intrusion classifiers on the same 28,996 held-out KDD Cup records.

| Classifier | Accuracy and errors | Balanced accuracy and macro F1 |
| :--- | :--- | :--- |
| Decision tree | 0.9993 (20 errors) | 0.8986 and 0.6078 |
| Random forest | 0.9997 (9 errors) | 0.8811 and 0.6072 |
| Extra trees | 0.9992 (24 errors) | 0.9113 and 0.6061 |
| Logistic regression | 0.9972 (80 errors) | 0.9141 and 0.5664 |

I grouped duplicates before splitting the 62,516 records and fitted preprocessing on the 33,520 training rows. The forest made eleven fewer errors than the tree, yet the tree recognised all three cases of one rare class and the forest recognised two. All four models missed the only case of another class. I would repeat the grouped evaluation before choosing a classifier.

![Destination bytes ranked first in my fitted decision tree. Importance here measures the reduction in impurity.](../Workshop-05-IDS/evidence/importance.png)

*Destination bytes ranked first in my fitted decision tree. Importance here measures the reduction in impurity.*

**Replication note.** The saved confusion matrices reproduce the original table. Repeating the fit changed logistic regression’s balanced accuracy from 0.9141 to 0.9115. [Compare both runs and check the calculations](../Workshop-05-IDS/experiment/README.md).

#### Sources and scope

My teller threat register, saved notebook output and grouped KDD Cup 1999 sample. The comparison covers a single split.

- [UCI • KDD Cup 1999 data](https://archive.ics.uci.edu/dataset/130/kdd)
- [Ten percent dataset • Source mirror](https://github.com/awantik/pyspark-learning/blob/master/kddcup.data_10_percent.gz)

[Back to contents](#cyber-threat-intelligence)

---

## Week 06

**Onion services and attribution** · [Open this week](../Workshop-06-Dark-Web/README.md)

### What could I tell the board?

[Report in Word](../Workshop-06-Dark-Web/Report.docx) · [Workshop in Word](../Workshop-06-Dark-Web/Workshop.docx) · [Observations in CSV](../Workshop-06-Dark-Web/evidence/observations.csv) · [Board briefing](../Presentation/Board-briefing.pdf)

In a simulated extortion case the sender claimed a link to LockBit and said customer records had been copied. I used my onion service diagram to work out which part of that story a client could actually verify.

![My planned speaking time • minutes. Opening 1, Business impact 1, Decision 2.](../Workshop-06-Dark-Web/evidence/comparison.svg)

#### What the connection establishes

The client checks a signed descriptor and learns where to send an introduction request. The introduction point passes that request on. The two circuits meet at the rendezvous point. Even a successful handshake at a lookalike address would only authenticate the service at that address.

Timing and volume might give an observer a reason to investigate. I would want independent evidence before naming an operator. A personal sign-in could reveal information about a user that the network itself had concealed.

#### My part of the briefing

I planned the opening, business impact and decision slides. I would ask the board to appoint an investigation lead, preserve records and agree a reporting time. Before recommending isolation I would ask which services depend on the affected systems. Evidence of data movement or an imminent outage would bring the update forward.

#### From onion service evidence to a board decision

I compared my protocol diagram with the three slides I drafted for a simulated extortion briefing. For each claim I recorded what the source could establish and which decision still needed evidence.

| Source in my work | What it supports | What I would do next |
| :--- | :--- | :--- |
| Diagram, introduction | A relay forwards the meeting request. | Keep the relay separate from the service operator in my analysis. |
| Diagram, handshake | The client can authenticate the expected service. | Verify the sender’s identity independently. |
| Opening slide, one minute | The scenario includes a demand and a threat of disclosure. | List data theft as an open question. |
| Impact slide, one minute | Isolation could interrupt dependent services. | Ask operations staff to check dependencies. |
| Decision slide, two minutes | The board can authorise evidence preservation immediately. | Request an update within 24 hours. |

My four minutes formed part of a planned 15-minute briefing. I would bring the update forward if evidence indicated an imminent outage or data theft. This exercise used a diagram and a draft scenario. I collected no live site observations.

![My diagram follows the introduction request and shows where the two circuits meet.](../Workshop-06-Dark-Web/evidence/rendezvous.png)

*My diagram follows the introduction request and shows where the two circuits meet.*

#### Sources and scope

My protocol diagram and individual speaking plan for a simulated group exercise. The scenario makes no claim about an actual incident.

- [Tor Project • Rendezvous specification](https://spec.torproject.org/rend-spec/)
- [Tor Project • Browser safety](https://support.torproject.org/tor-browser/security/using-tb-safely/)
- [Dingledine et al. • Tor, §6](https://www.usenix.org/legacy/events/sec04/tech/full_papers/dingledine/dingledine_html/)

[Back to contents](#cyber-threat-intelligence)

---

## Week 07

**Wazuh on Windows** · [Open this week](../Workshop-07-Wazuh-Deployment/README.md)

### The quieter endpoint came first

[Report in Word](../Workshop-07-Wazuh-Deployment/Report.docx) · [Workshop in Word](../Workshop-07-Wazuh-Deployment/Workshop.docx) · [Observations in CSV](../Workshop-07-Wazuh-Deployment/evidence/observations.csv)

I initially tried to register a second Windows agent from another PowerShell window. That replaced my existing host registration. Installing the agent inside the VMware guest gave me two separate endpoints, which I checked against the operating system builds.

![Medium alerts by endpoint. Windows host 85, Windows guest 715.](../Workshop-07-Wazuh-Deployment/evidence/comparison.svg)

#### How much of the day did I see?

The dashboard query covered 24 hours. Its first matching event appeared at 16:09:33 UTC and the window ended at 16:59:14. I had less than an hour of observed activity. The gap at the start could easily disappear in a chart labelled “last day”.

The host dominated total volume. On the guest, rule 19007 produced 704 configuration alerts in about eleven seconds. I would group those checks by scan time before counting outstanding problems.

#### Why I would review the guest

Neither endpoint generated a critical alert. The inventory nevertheless matched 32 distinct critical CVEs to a single guest build condition. I would establish which affected services the guest uses, verify its update status and compare the same identifiers after another inventory cycle. I saw no evidence here that anyone had exploited them.

#### Why the quieter Windows guest came first

I grouped the Wazuh alert export by endpoint and severity, counting repeated events separately. I then counted distinct critical findings in the vulnerability inventory. The two sources measure different things.

| Measure | Windows host | Windows guest |
| :--- | :--- | :--- |
| Low alerts | 6,359 | 406 |
| Medium alerts | 85 | 715 |
| High alerts | 0 | 0 |
| Critical alerts | 0 | 0 |
| All alerts | 6,444 | 1,121 |
| Critical inventory findings | 0 | 32 |

The totals reconcile to 7,565 alerts. Process creation accounted for 5,955 on the host. One configuration rule produced 704 of the guest’s 715 medium alerts. All 32 critical inventory findings on the guest shared a build condition, so I would check service use and update status there first. All matches fell in the last hour of the query window. Neither event volume nor a version match establishes exploitation.

#### Sources and scope

My Windows 11 host and guest inventory and Wazuh alert export, 17 December 2026. Results cover the observed interval only.

- [Wazuh • Security configuration assessment](https://documentation.wazuh.com/current/user-manual/capabilities/sec-config-assessment/index.html)
- [Wazuh • Vulnerability detection](https://documentation.wazuh.com/current/user-manual/capabilities/vulnerability-detection/how-it-works.html)

[Back to contents](#cyber-threat-intelligence)

---

## Week 08

**SSH monitoring** · [Open this week](../Workshop-08-Wazuh-Detection/README.md)

### Three logins before collection

[Report in Word](../Workshop-08-Wazuh-Detection/Report.docx) · [Workshop in Word](../Workshop-08-Wazuh-Detection/Workshop.docx) · [Observations in CSV](../Workshop-08-Wazuh-Detection/evidence/observations.csv)

I started with a discrepancy in a 15-minute window on 17 December 2026. The last successful SSH login came from the virtual adapter on my own Windows host. The DHCP lease placed the other lab machine elsewhere. Blocking the source would have interrupted my access.

![Successful SSH logins. Ubuntu journal 9, Wazuh matches 6, Before collection 3.](../Workshop-08-Wazuh-Detection/evidence/comparison.svg)

#### Where collection actually began

The third login occurred at 17:59:18 UTC. Six seconds later the collector began reading the journal. I matched each subsequent login using its original timestamp, process ID and source port. All six matches carried rule 5715.

The last Wazuh alert was stamped 18:00:52. Ubuntu recorded the login at 18:01:40. I would check both clocks before trying to measure detection delay. Alert time alone even gave the events the wrong apparent order across the two systems.

#### What the offline test added

Separate synthetic records exercised rules 5760 and 5763. That showed how the rules classified failures. The observed journal contained successful public key administration and no failed passwords during the interval. I found no basis for reporting a live brute-force incident.

#### Reconciling the SSH journal with Wazuh

I compared a 15-minute slice of the Ubuntu journal with the Wazuh event export. I split the journal at collector startup and matched later entries by event time, process and source port. I excluded the separate synthetic test.

| Comparison | Journal | Wazuh export |
| :--- | :--- | :--- |
| Successful logins before collection | 3 | 0 matches |
| Successful logins after collection began | 6 | 6 matches |
| All successful logins | 9 | 6 matches |
| Time between first and last matched records | 112 seconds | 5.3 seconds by alert time |
| Last matched login, UTC | 18:01:40 | 18:00:52 by alert time |

The third login preceded collection by six seconds. Restricting the comparison to the monitored interval accounts for all six subsequent logins. The timestamps still disagree, so I would check the clocks before estimating detection delay. The journal showed no failed passwords in this interval.

#### Sources and scope

My Ubuntu journal, Wazuh export, virtual network records and separate offline rule tests from 17 December 2026.

- [Wazuh • SSH rule definitions](https://github.com/wazuh/wazuh/blob/v4.14.10/ruleset/rules/0095-sshd_rules.xml)
- [Wazuh • Rule testing](https://documentation.wazuh.com/4.14/user-manual/ruleset/testing.html)
- [MITRE ATT&CK • T1110](https://attack.mitre.org/techniques/T1110/)

[Back to contents](#cyber-threat-intelligence)

---

## Week 09

**MISP deployment** · [Open this week](../Workshop-09-MISP-Setup/README.md)

### Who could see a labelled event?

[Report in Word](../Workshop-09-MISP-Setup/Report.docx) · [Workshop in Word](../Workshop-09-MISP-Setup/Workshop.docx) · [Observations in CSV](../Workshop-09-MISP-Setup/evidence/observations.csv)

Docker completed its test on my local Ubuntu Server VM. MISP stopped during its first startup when the modules service failed a health check. By the time I inspected it, the service was healthy. I retried with the same images so that I could tell whether those images worked.

![TLP taxonomy • local setup. Available entries 8, Active markings 5.](../Workshop-09-MISP-Setup/evidence/comparison.svg)

#### From a web response to a role

The sign-in page returned HTTP 200 after the retry. I then checked the organisation and standard User role in MISP 3.0.1. The status code alone could not tell me which role the account held. I still have no explanation for the first health check failure.

#### A label and a permission

I activated five entries in the Traffic Light Protocol taxonomy. Under FIRST’s guidance, TLP:AMBER can include a client who needs information for protection. TLP:AMBER+STRICT restricts circulation to the recipient’s organisation.

I would use a harmless test event and compare the view from two organisations before trusting the distribution settings. Seeing the right tag in my own account only showed me what I had selected.

#### MISP startup and sharing checks

I compared the container status log with the web response, the application’s role display and the classification tables. Each check answered a separate question about whether the lab was ready to use.

| Evidence source | Observed result | What this establishes |
| :--- | :--- | :--- |
| Docker test output | Test container completed | The container runtime worked before MISP started. |
| Compose health history | One initial failure, then five healthy services | The same images worked on retry. The cause of the delay remains open. |
| Web response log | HTTP 200 | The application served its sign-in page. |
| Role display | Standard user role active | The account had an ordinary member’s role. |
| Database counts | 148 galaxies and 185 taxonomies | The local collections contained classification data. |
| Tag list and taxonomy | 5 active markings from 8 entries | The selectable labels were a subset of the catalogue. |

The enabled markings record how recipients should handle information. To assess actual visibility, I would compare access to a harmless event from two different organisations. I did not run that comparison.

#### Sources and scope

Local Compose health history, MISP role view, taxonomy counts and tag list. The lab ran on Ubuntu Server 24.04 in VMware.

- [Docker • Ubuntu](https://docs.docker.com/engine/install/ubuntu/)
- [MISP • Docker deployment](https://github.com/MISP/misp-docker)
- [FIRST • TLP 2.0](https://www.first.org/tlp/)

[Back to contents](#cyber-threat-intelligence)

---

## Week 10

**MISP correlation** · [Open this week](../Workshop-10-MISP-Intelligence/README.md)

### One match, two different files

[Report in Word](../Workshop-10-MISP-Intelligence/Report.docx) · [Workshop in Word](../Workshop-10-MISP-Intelligence/Workshop.docx) · [Observations in CSV](../Workshop-10-MISP-Intelligence/evidence/observations.csv)

MISP linked my Formbook record to an AgentTesla event. I opened the correlation because I wanted to know what I could reasonably pass to the next shift. The only shared value was application/x-dosexec, a common format for Windows executables.

![Attributes in four MISP events. File object fields 32, Standalone attributes 6.](../Workshop-10-MISP-Intelligence/evidence/comparison.svg)

#### How specific was the match?

The SHA-256 values differed. In the Formbook case the filename referred to a decoded file, so I also had to check which stage I was comparing. Different files could belong to one campaign, but the common format gave me little reason to join these records. I would look for independent evidence of a shared delivery source.

I also checked the installer case against Cyble’s September 2023 report. A spelling discrepancy changed the domain. I corrected the entry and left automatic detection off for the two network indicators. I would want current local evidence before recommending a block. The installer event linked Cobalt Strike to eight ATT&CK entries from the reported incident.

#### What I left unresolved

The comparison log flagged the Mirai telfhash value. I would leave that field out of alerts while checking the unpacked file against its source. The four events remained unpublished. They describe public reports and give me no evidence of a local infection.

#### Reconciling four MISP file records

I split the dashboard total into fields held inside each file object and attributes stored separately. The local comparison log gave me a second check on the values imported from public reports.

| Record in the event list | File fields and separate attributes | Result of review |
| :--- | :--- | :--- |
| Installer | 4 + 3 = 7 | I corrected a spelling discrepancy against the original incident report. |
| Payment-themed executable | 9 + 1 = 10 | The comparison log recorded no field differences. |
| Decoded executable | 10 + 1 = 11 | The correlation panel showed only a common executable format shared with the payment-themed file. |
| Unpacked executable | 9 + 1 = 10 | The comparison log flagged one field for separate review. |
| All four records | 32 + 6 = 38 | The sum agreed with the dashboard. |

A count alone would have missed the discrepancy in the unpacked file. I would withhold the disputed value from alerts. I also kept the two Windows cases separate because a shared format provides little evidence of a common campaign.

![The MISP panel lists one shared value, the Windows executable format.](../Workshop-10-MISP-Intelligence/evidence/correlation.png)

*The MISP panel lists one shared value, the Windows executable format.*

#### Sources and scope

Four local MISP events, my comparison log, the Cyble incident report and public MalwareBazaar metadata.

- [Cyble • Fake installer report, 2023](https://cyble.com/blog/covert-delivery-of-cobalt-strike-beacon-via-sophos-phishing-website/)
- [MISP • Data model](https://www.misp-project.org/datamodels/)

[Back to contents](#cyber-threat-intelligence)

---

## Week 11

**MISP review and sharing** · [Open this week](../Workshop-11-MISP-Analysis/README.md)

### Why I stopped before importing again

[Report in Word](../Workshop-11-MISP-Analysis/Report.docx) · [Workshop in Word](../Workshop-11-MISP-Analysis/Workshop.docx) · [Observations in CSV](../Workshop-11-MISP-Analysis/evidence/observations.csv)

The Week 11 guide repeated Week 10. I extended my existing MISP work with three further records and kept the earlier installer event intact. Two dashboard views then gave me different totals. Before adding anything else I counted the fields in each new object.

![MISP attribute reconciliation. Earlier total 38, Added fields and links 31, Reconciled total 69.](../Workshop-11-MISP-Analysis/evidence/comparison.svg)

#### What a match would mean

For the AsyncRAT ZIP archive, a matching mail gateway record could establish that the archive reached the gateway. I would still check whether anyone extracted it and whether a process started on the device. For the LummaStealer executable I would check process starts directly. For the RemcosRAT script I would look at script host records and child processes.

I verified the three file hashes against the source metadata. The family names remained the source’s classifications. I did not handle any samples.

#### A smaller handover

I previewed five fields per record locally. I chose the hash, file type, source link, reported signature and handling label. Before sharing I would agree how the recipient should report a match without naming a user. I sent nothing. The original events and the three additions remained unpublished in MISP.

#### Accounting for 31 additional attributes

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

#### Sources and scope

My follow-up event list, dashboard views and local JSON preview. Only aggregate findings appear here.

- [FIRST • Traffic Light Protocol 2.0](https://www.first.org/tlp/)
- [MISP • Data model](https://www.misp-project.org/datamodels/)

[Back to contents](#cyber-threat-intelligence)

---
