[← W07](../Workshop-07-Wazuh-Deployment/README.md) · [Index](../README.md) · [W09 →](../Workshop-09-MISP-Setup/README.md)

**6CS031   /   Week 08   /   SSH monitoring**

# Three logins before collection

[Report in Word](Report.docx) · [Workshop in Word](Workshop.docx) · [Observations in CSV](evidence/observations.csv)

I started with a discrepancy in a 15-minute window on 17 December 2026. The last successful SSH login came from the virtual adapter on my own Windows host. The DHCP lease placed the other lab machine elsewhere. Blocking the source would have interrupted my access.

![Successful SSH logins. Ubuntu journal 9, Wazuh matches 6, Before collection 3.](evidence/comparison.svg)

## Where collection actually began

The third login occurred at 17:59:18 UTC. Six seconds later the collector began reading the journal. I matched each subsequent login using its original timestamp, process ID and source port. All six matches carried rule 5715.

The last Wazuh alert was stamped 18:00:52. Ubuntu recorded the login at 18:01:40. I would check both clocks before trying to measure detection delay. Alert time alone even gave the events the wrong apparent order across the two systems.

## What the offline test added

Separate synthetic records exercised rules 5760 and 5763. That showed how the rules classified failures. The observed journal contained successful public key administration and no failed passwords during the interval. I found no basis for reporting a live brute-force incident.

## Reconciling the SSH journal with Wazuh

I compared a 15-minute slice of the Ubuntu journal with the Wazuh event export. I split the journal at collector startup and matched later entries by event time, process and source port. I excluded the separate synthetic test.

| Comparison | Journal | Wazuh export |
| :--- | :--- | :--- |
| Successful logins before collection | 3 | 0 matches |
| Successful logins after collection began | 6 | 6 matches |
| All successful logins | 9 | 6 matches |
| Time between first and last matched records | 112 seconds | 5.3 seconds by alert time |
| Last matched login, UTC | 18:01:40 | 18:00:52 by alert time |

The third login preceded collection by six seconds. Restricting the comparison to the monitored interval accounts for all six subsequent logins. The timestamps still disagree, so I would check the clocks before estimating detection delay. The journal showed no failed passwords in this interval.

## Sources and scope

My Ubuntu journal, Wazuh export, virtual network records and separate offline rule tests from 17 December 2026.

- [Wazuh • SSH rule definitions](https://github.com/wazuh/wazuh/blob/v4.14.10/ruleset/rules/0095-sshd_rules.xml)
- [Wazuh • Rule testing](https://documentation.wazuh.com/4.14/user-manual/ruleset/testing.html)
- [MITRE ATT&CK • T1110](https://attack.mitre.org/techniques/T1110/)

---

[← W07](../Workshop-07-Wazuh-Deployment/README.md) · [Index](../README.md) · [W09 →](../Workshop-09-MISP-Setup/README.md)
