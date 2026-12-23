[← W02](../Workshop-02-Maltego/README.md) · [Portfolio index](../README.md) · [W04 →](../Workshop-04-Threat-Modelling/README.md)

**6CS031   /   Week 03   /   ANY.RUN and VirusTotal**

# Evidence for attempted credential collection

[Report in Word](Report.docx) · [Workshop in Word](Workshop.docx)

> **Finding**  The sandbox recorded credential alerts and a mail connection. It left successful collection and delivery unconfirmed.
>
> **Decision**  Prioritise a comparison with server acceptance logs before escalating the incident as a data loss.

## Process history and the mail exchange

In a 58-second Windows 10 recording, I traced RegSvcs.exe back to the parent process that created four temporary files. The child’s timeline and alerts appear in Figures 1 and 2. The sandbox identified Agent Tesla in memory and reported possible credential access. I could verify a request to encrypt the mail session (Figure 3). I saw no receipt for a delivered message.

![Child process timeline from the Agent Tesla session, beginning 712 milliseconds into the run.](evidence/process-timeline.png)

*Figure 1. Child process timeline from the Agent Tesla session, beginning 712 milliseconds into the run.*

![The process panel shows memory detections and possible collection. The mapping table covers selected evidence across four cases.](evidence/process-alerts.png)

*Figure 2. The process panel shows memory detections and possible collection. The mapping table covers selected evidence across four cases.*

![The recorded STARTTLS request concerns transport encryption. Message delivery remains unverified.](evidence/mail-request.png)

*Figure 3. The recorded STARTTLS request concerns transport encryption. Message delivery remains unverified.*

## Limits of attribution

Using the Diamond Model, I could describe a suspected collection capability and the mail infrastructure it contacted. The recording identified neither the operator nor a real victim. The mail server’s location adds no reliable evidence about the operator. That distinction kept me from treating an infrastructure observation as attribution.

## Separate execution histories

My public ANY.RUN searches for two other files returned no analysis in the 16 May to 12 November 2026 window. I used matching VirusTotal reports instead. For the second file, two service entries justify checking for a start after reboot. A fourth case, AsyncRAT, showed scheduled activity. Its network signature left exploitation unresolved. I kept each case separate because the reports can combine observations from different runs.

## Indicator inventory and ATT&CK assessment

I reconciled the 16 entries in my CSV with my 17-entry manual register. The additional item is a shared resolver from the second file report. The counts below preserve each indicator category without publishing values.

## Indicator inventory

| Case | Count | Observed categories |
| :--- | :--- | :--- |
| Agent Tesla | 5 | 2 file digests, mail domain, network endpoint, process |
| DcRAT label | 3 | File digest, domain, dropped file |
| Gulpix or Sfuzuan labels | 6 | 2 file digests, 2 domains, 2 services |
| AsyncRAT | 3 | File digest, 2 domains |

[Download this table as CSV](evidence/observations.csv)

## Eight selected ATT&CK mappings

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

[Download this table as CSV](evidence/assessment.csv)

VirusTotal recorded 65 of 72 detections for the first comparison file and 61 of 71 for the second. These ratios measure engine agreement. They cannot establish persistence or transfer.

## Evidence and references

ANY.RUN process and network captures, two VirusTotal behaviour reports and a manual indicator register reviewed on 12 November 2026.

- [MITRE ATT&CK. Query Registry](https://attack.mitre.org/techniques/T1012/)
- [MITRE ATT&CK. Mail Protocols](https://attack.mitre.org/techniques/T1071/003/)
- [ANY.RUN. Malware analysis reporting](https://any.run/cybersecurity-blog/malware-analysis-report/)
- [Caltagirone, Pendergast and Betz (2013). The Diamond Model of Intrusion Analysis](https://www.semanticscholar.org/paper/The-Diamond-Model-of-Intrusion-Analysis-Caltagirone-Pendergast/6ca4981f4f0c31f8af717d387fc9a1691be81353)

---

[← W02](../Workshop-02-Maltego/README.md) · [Portfolio index](../README.md) · [W04 →](../Workshop-04-Threat-Modelling/README.md)
