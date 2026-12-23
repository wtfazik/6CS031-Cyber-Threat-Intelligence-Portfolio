[← W08](../Workshop-08-Wazuh-Detection/README.md) · [Index](../README.md) · [W10 →](../Workshop-10-MISP-Intelligence/README.md)

**6CS031   /   Week 09   /   MISP deployment**

# Who could see a labelled event?

[Report in Word](Report.docx) · [Workshop in Word](Workshop.docx) · [Observations in CSV](evidence/observations.csv)

Docker completed its test on my local Ubuntu Server VM. MISP stopped during its first startup when the modules service failed a health check. By the time I inspected it, the service was healthy. I retried with the same images so that I could tell whether those images worked.

![TLP taxonomy • local setup. Available entries 8, Active markings 5.](evidence/comparison.svg)

## From a web response to a role

The sign-in page returned HTTP 200 after the retry. I then checked the organisation and standard User role in MISP 3.0.1. The status code alone could not tell me which role the account held. I still have no explanation for the first health check failure.

## A label and a permission

I activated five entries in the Traffic Light Protocol taxonomy. Under FIRST’s guidance, TLP:AMBER can include a client who needs information for protection. TLP:AMBER+STRICT restricts circulation to the recipient’s organisation.

I would use a harmless test event and compare the view from two organisations before trusting the distribution settings. Seeing the right tag in my own account only showed me what I had selected.

## MISP startup and sharing checks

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

## Sources and scope

Local Compose health history, MISP role view, taxonomy counts and tag list. The lab ran on Ubuntu Server 24.04 in VMware.

- [Docker • Ubuntu](https://docs.docker.com/engine/install/ubuntu/)
- [MISP • Docker deployment](https://github.com/MISP/misp-docker)
- [FIRST • TLP 2.0](https://www.first.org/tlp/)

---

[← W08](../Workshop-08-Wazuh-Detection/README.md) · [Index](../README.md) · [W10 →](../Workshop-10-MISP-Intelligence/README.md)
