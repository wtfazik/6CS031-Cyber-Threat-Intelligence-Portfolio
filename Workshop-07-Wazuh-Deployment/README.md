[← W06](../Workshop-06-Dark-Web/README.md) · [Index](../README.md) · [W08 →](../Workshop-08-Wazuh-Detection/README.md)

**6CS031   /   Week 07   /   Wazuh on Windows**

# The quieter endpoint came first

[Report in Word](Report.docx) · [Workshop in Word](Workshop.docx) · [Observations in CSV](evidence/observations.csv)

I initially tried to register a second Windows agent from another PowerShell window. That replaced my existing host registration. Installing the agent inside the VMware guest gave me two separate endpoints, which I checked against the operating system builds.

![Medium alerts by endpoint. Windows host 85, Windows guest 715.](evidence/comparison.svg)

## How much of the day did I see?

The dashboard query covered 24 hours. Its first matching event appeared at 16:09:33 UTC and the window ended at 16:59:14. I had less than an hour of observed activity. The gap at the start could easily disappear in a chart labelled “last day”.

The host dominated total volume. On the guest, rule 19007 produced 704 configuration alerts in about eleven seconds. I would group those checks by scan time before counting outstanding problems.

## Why I would review the guest

Neither endpoint generated a critical alert. The inventory nevertheless matched 32 distinct critical CVEs to a single guest build condition. I would establish which affected services the guest uses, verify its update status and compare the same identifiers after another inventory cycle. I saw no evidence here that anyone had exploited them.

## Why the quieter Windows guest came first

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

## Sources and scope

My Windows 11 host and guest inventory and Wazuh alert export, 17 December 2026. Results cover the observed interval only.

- [Wazuh • Security configuration assessment](https://documentation.wazuh.com/current/user-manual/capabilities/sec-config-assessment/index.html)
- [Wazuh • Vulnerability detection](https://documentation.wazuh.com/current/user-manual/capabilities/vulnerability-detection/how-it-works.html)

---

[← W06](../Workshop-06-Dark-Web/README.md) · [Index](../README.md) · [W08 →](../Workshop-08-Wazuh-Detection/README.md)
