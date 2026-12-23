[← W06](../Workshop-06-Dark-Web/README.md) · [Portfolio index](../README.md) · [W08 →](../Workshop-08-Wazuh-Detection/README.md)

**6CS031   /   Week 07   /   Wazuh on Windows**

# Windows alert volume and patch priority

[Report in Word](Report.docx) · [Workshop in Word](Workshop.docx) · [All 32 critical findings](evidence/inventory.csv) · [Medium alert totals](evidence/medium-alerts.csv) · [Inventory by severity](evidence/inventory-counts.csv) · [Configuration checks](evidence/configuration.csv)

> **Finding**  The Windows guest produced only 1,121 of 7,565 alerts but accounted for all 32 critical vulnerability findings.
>
> **Decision**  Review the guest first. Confirm which affected components are in use before scheduling an update.

## Checking the deployment

My second installation on the host replaced its existing registration. Installing inside the VMware guest gave me two active endpoints on Wazuh 4.14.10. Figure 1 shows their distinct Windows 11 Pro builds. The 24-hour query ended at 16:59:14 UTC, yet the first match appeared at 16:09:33 that day. I cannot infer what happened during the earlier hours.

![The endpoint list shows the host above the guest, each with a different Windows 11 Pro build.](evidence/windows-builds.png)

*Figure 1. The endpoint list shows the host above the guest, each with a different Windows 11 Pro build.*

## Where the volume came from

I traced 5,955 host alerts to process creation. Each exported row paired Windows Security Auditing event 4688 with Wazuh rule 67027. The export identifies the source but leaves the audit policy settings unknown. On the guest, 704 configuration alerts arrived in about eleven seconds. Those 704 events under rule 19007 account for 88% of all 800 medium alerts. I would group them by check and scan time before allocating reviews.

## Checking applicability

The host still had 20 high inventory findings (Figure 2). Its 27% configuration score came from an Enterprise benchmark applied to Pro (Figure 3). I would check each control’s relevance before changing a setting. On the guest, all 32 critical findings shared a version condition. I found no evidence of exploitation in the export. I would start with the components in active use, then compare the 32 identifiers with a fresh scan after an approved update.

![Host inventory with zero critical and 20 high findings.](evidence/host-inventory.png)

*Figure 2. Host inventory with zero critical and 20 high findings.*

![Host configuration assessment and empty recent file event list.](evidence/policy-check.png)

*Figure 3. Host configuration assessment and empty recent file event list.*

## Endpoint counts and critical inventory

I grouped alerts by endpoint and rule level, retaining repeat events. I counted distinct critical CVEs separately. The guest build fell below the scanner threshold of 10.0.26300.9711.

## Alert counts by Wazuh rule level

| Measure | Host | Guest |
| :--- | :--- | :--- |
| Low (0–6) | 6,359 | 406 |
| Medium (7–11) | 85 | 715 |
| High (12–14) | 0 | 0 |
| Critical (15+) | 0 | 0 |
| All alerts | 6,444 | 1,121 |
| Critical inventory findings | 0 | 32 |

[Download this table as CSV](evidence/observations.csv)

## Ten guest findings tied at the highest recorded score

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

[Download this table as CSV](evidence/assessment.csv)

Thirty records scored 9.8 and two scored 9.0. I broke ties by ascending CVE number. The local inventory contains no verified update number. Confirm applicability with the vendor and compare the next inventory after patching.

## Evidence and references

Local Wazuh dashboard captures, Windows agent summaries, alert export and critical vulnerability inventory, 17 December 2026.

- [Wazuh. Vulnerability detection](https://documentation.wazuh.com/current/user-manual/capabilities/vulnerability-detection/how-it-works.html)
- [Wazuh. Security configuration assessment](https://documentation.wazuh.com/current/user-manual/capabilities/sec-config-assessment/index.html)

---

[← W06](../Workshop-06-Dark-Web/README.md) · [Portfolio index](../README.md) · [W08 →](../Workshop-08-Wazuh-Detection/README.md)
