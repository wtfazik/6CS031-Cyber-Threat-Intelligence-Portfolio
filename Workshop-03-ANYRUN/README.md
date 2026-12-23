[← W02](../Workshop-02-Maltego/README.md) · [Index](../README.md) · [W04 →](../Workshop-04-Threat-Modelling/README.md)

**6CS031   /   Week 03   /   ANY.RUN and VirusTotal**

# Did a message leave the machine?

[Report in Word](Report.docx) · [Workshop in Word](Workshop.docx) · [Observations in CSV](evidence/observations.csv)

In the Agent Tesla recording I followed a child process back to the parent that also created four temporary files. The registry reads supported an ATT&CK mapping to Query Registry (T1012). I could see why the credential alerts warranted investigation, but the recording did not establish which secret, if any, the process obtained.

![Indicators in the review. CSV records 16, Manual register 17.](evidence/comparison.svg)

## Where the mail evidence stops

The transcript showed a server greeting and a STARTTLS request. I kept the mail protocol mapping tentative. To decide whether data left the machine I would match the process timeline against the mail server’s acceptance and delivery records. The location of a mail server tells me little about who operated the sample.

## Keeping runs separate

My search between 16 May and 12 November 2026 found no public ANY.RUN analysis for the other two assigned files. I used VirusTotal reports for those comparisons. Combining their observations into a single timeline would imply that events from separate environments happened together. The labels included DcRAT for the first file and Gulpix or Sfuzuan for the second.

The engine votes helped me prioritise review. For the second file I would look for evidence that either reported service started after a restart. That would carry more weight than seeing a shared resolver in the indicator list. In a separate AsyncRAT case, I would check the scheduled task history before treating the network alert as proof of exploitation.

## What the sandbox records established

I separated observations from a single 58-second sandbox session from two file reports that aggregate multiple runs. For each source I recorded which conclusion would need additional evidence.

| Evidence source | Observation | Remaining question |
| :--- | :--- | :--- |
| Process history | Four temporary files and a child process | Which activity belonged to the child? |
| Mail transcript | A greeting and a request for encryption | Did the server accept a message? |
| First file report | 65 of 72 engines flagged the file | Did the reported input capture succeed? |
| Second file report | 61 of 71 engines flagged the file | Did either of the two services start after a restart? |
| Manual register | 17 indicators and eight technique mappings | Why did the CSV contain only 16 entries? |

I traced the extra entry to a shared resolver in the second report. Its presence has limited value without corroboration. Neither assigned file had a public ANY.RUN analysis in the original search window, so I used VirusTotal for the two comparisons and kept their observations separate from the recorded session.

## Sources and scope

ANY.RUN session notes, two VirusTotal file reports and my manual indicator register. Sample links, destinations and authentication data are withheld.

- [MITRE ATT&CK • Query Registry](https://attack.mitre.org/techniques/T1012/)
- [MITRE ATT&CK • Mail protocols](https://attack.mitre.org/techniques/T1071/003/)

---

[← W02](../Workshop-02-Maltego/README.md) · [Index](../README.md) · [W04 →](../Workshop-04-Threat-Modelling/README.md)
