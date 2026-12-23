[← W07](../Workshop-07-Wazuh-Deployment/README.md) · [Portfolio index](../README.md) · [W09 →](../Workshop-09-MISP-Setup/README.md)

**6CS031   /   Week 08   /   SSH monitoring**

# SSH collection gaps and conflicting clocks

[Report in Word](Report.docx) · [Workshop in Word](Workshop.docx)

> **Finding**  Wazuh recorded all six SSH logins after journal collection began. Three earlier successes explain the gap with Ubuntu.
>
> **Decision**  The observed logins fit routine administration. Check clock histories before using these alerts to measure detection speed.

## Checking the source

I compared the Ubuntu journal and Wazuh export from 17:48 to 18:03 UTC. The journal contained nine successes. The six dashboard hits showed successful authentication (Figure 1). The final login came from my Windows virtual adapter. VMware Tools and the DHCP lease placed Kali elsewhere. Blocking the recorded source would have interrupted my own access.

![The six filtered events show successful SSH authentication under rule 5715.](evidence/ssh-success.png)

*Figure 1. The six filtered events show successful SSH authentication under rule 5715.*

## Testing the timing explanation

The third login preceded collector startup by six seconds (Figure 2). The next six spanned 112 seconds in Ubuntu but only 5.299 seconds in Wazuh (Figure 4). A constant clock offset preserves elapsed time. Batch processing might compress the alert times, but on synchronised clocks it cannot explain an alert apparently arriving 47.640 seconds before its source event. A clock adjustment in a virtual machine remains possible.

![The Ubuntu journal marks the start of collection at 17:59:24 UTC.](evidence/collector-start.png)

*Figure 2. The Ubuntu journal marks the start of collection at 17:59:24 UTC.*

![Elapsed time from each system’s first record. The six alerts cluster within 5.299 seconds.](evidence/elapsed.png)

*Figure 4. Elapsed time from each system’s first record. The six alerts cluster within 5.299 seconds.*

## Separating the offline test

The journal showed no failed passwords. In a separate synthetic test, rule 5760 classified failures as password guessing. Only one test series produced rule 5763 for brute force (Figure 3). That result tells me how the rules classified the test records. It gives me no evidence of a live attack.

![The offline test output shows one aggregate classification across two synthetic series.](evidence/offline-results.png)

*Figure 3. The offline test output shows one aggregate classification across two synthetic series.*

## Six matched logins across two clocks

I matched journal entries to exported events by the original log time, process and source port. I subtracted each journal time from its alert timestamp. Negative values indicate an earlier alert clock reading.

## Matched events on 17 December 2026

| Journal UTC | Alert UTC | Difference (s) |
| :--- | :--- | :--- |
| 17:59:48 | 18:00:47.061 | +59.061 |
| 18:00:01 | 18:00:47.962 | +46.962 |
| 18:00:41 | 18:00:48.238 | +7.238 |
| 18:01:02 | 18:00:48.376 | −13.624 |
| 18:01:21 | 18:00:50.839 | −30.161 |
| 18:01:40 | 18:00:52.360 | −47.640 |

[Download this table as CSV](evidence/observations.csv)

## Observed and synthetic evidence

| Source | Result | Interpretation |
| :--- | :--- | :--- |
| Live journal | Nine successes | Three before collection |
| Live dashboard | Six rule 5715 matches | Valid Accounts and Remote Services |
| Offline samples | Two sets of nine entries | One aggregate brute-force alert |

[Download this table as CSV](evidence/assessment.csv)

The journal records whole seconds. The displayed differences retain the export’s precision, so they cannot establish millisecond latency. The saved material lacks time synchronisation status. The next check is to compare guest and manager clock histories with collector activity, then repeat a benign login after synchronisation.

## Evidence and references

Ubuntu journal, Wazuh event export, virtual network records and a separate offline rule test, 17 December 2026.

- [Wazuh 4.14.10. SSH rule definitions](https://github.com/wazuh/wazuh/blob/v4.14.10/ruleset/rules/0095-sshd_rules.xml)
- [Wazuh. Testing decoders and rules](https://documentation.wazuh.com/4.14/user-manual/ruleset/testing.html)
- [MITRE ATT&CK. Brute Force](https://attack.mitre.org/techniques/T1110/)

---

[← W07](../Workshop-07-Wazuh-Deployment/README.md) · [Portfolio index](../README.md) · [W09 →](../Workshop-09-MISP-Setup/README.md)
