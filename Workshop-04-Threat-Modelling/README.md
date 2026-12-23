[← W03](../Workshop-03-ANYRUN/README.md) · [Portfolio index](../README.md) · [W05 →](../Workshop-05-IDS/README.md)

**6CS031   /   Week 04   /   STRIDE and Microsoft TMT**

# Attendance disclosure across a trust boundary

[Report in Word](Report.docx) · [Workshop in Word](Workshop.docx)

> **Finding**  Two disclosure cases exposed a gap in my attendance model. Database permissions alone cannot guarantee that the portal returns the right student’s record.
>
> **Decision**  Keep the response case open until the model link is reconciled and two accounts pass a separation test.

## Tracing the return path

I followed a request through the Canvas portal to the attendance application and SQL store in Figure 1. Students enter over HTTPS and staff through a VPN. They use separate directory paths. Even if the application can query only the attendance table, that table still holds rows for many students. The portal must restrict what each account receives.

![The data flow diagram shows 13 elements and 26 directed flows. The dashed outline marks the data centre trust boundary.](evidence/attendance-flow.png)

*Figure 1. The data flow diagram shows 13 elements and 26 directed flows. The dashed outline marks the data centre trust boundary.*

## Reviewing generated threats

Privilege escalation accounted for 32 of 66 entries. The generator evaluates individual interactions, so similar warnings can recur across flows. I compared two distinct decisions, request integrity at the portal and group membership at the VPN. I found no basis to dismiss the other 30 as duplicates. Their frequency alone cannot set priorities.

## The unresolved link

I added case 66 to capture disclosure on the return path. Analysis View says “Deleted” (Figure 2), although the stored endpoints and flow reference match the response. The export also predates my revised VPN note. A fresh export and a test that checks both returned fields and the cached page after switching accounts are still needed.

![The selected disclosure case remains in a list of 66 threats. Its interaction field reads “Deleted”.](evidence/interaction.png)

*Figure 2. The selected disclosure case remains in a list of 66 threats. Its interaction field reads “Deleted”.*

## Twelve proposed controls and residual concerns

I reconciled 65 generated entries and one manual addition in Microsoft Threat Modeling Tool 2016. The worksheet’s 58 entries belong to its example model. I selected two cases per STRIDE category. Priorities are qualitative judgements. Residual concerns assume the proposed controls work.

## STRIDE review by model entry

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

[Download this table as CSV](evidence/observations.csv)

The export lists 12 entries awaiting investigation and 54 marked “Not Started”. No test results confirm these controls. A cached record crossing accounts would fail the proposed disclosure test.

## Two separate acceptance tests

For case 65, the application account should return attendance data and refuse a query outside its purpose. Case 66 needs a second check at the portal. A successful database permissions test can leave the response path vulnerable.

## Evidence and references

Canvas scenario diagram, saved threat entries and Microsoft Threat Modeling Tool export dated 12 November 2026.

- [Microsoft Learn. Getting started with the Threat Modeling Tool](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-getting-started)
- [OWASP. Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html)

---

[← W03](../Workshop-03-ANYRUN/README.md) · [Portfolio index](../README.md) · [W05 →](../Workshop-05-IDS/README.md)
