[← W08](../Workshop-08-Wazuh-Detection/README.md) · [Portfolio index](../README.md) · [W10 →](../Workshop-10-MISP-Intelligence/README.md)

**6CS031   /   Week 09   /   MISP deployment**

# MISP readiness and event visibility

[Report in Word](Report.docx) · [Workshop in Word](Workshop.docx)

> **Finding**  After a failed startup check, all five MISP services reported healthy. The five sharing labels I enabled left access across organisations unverified.
>
> **Decision**  Keep sensitive reports out of the lab until an ordinary user in a second organisation fails to retrieve a restricted test event.

## The failed startup check

Docker ran its test container on Ubuntu Server 24.04 in VMware. I used this local instance in place of Azure. My notes record that the modules service failed its initial health check. By the next inspection it was healthy. I retried the web service using the original images. Figure 1 shows the result. That success makes a persistent image fault less likely. The original failure log is missing, so I cannot distinguish slow initialisation from a temporary dependency failure.

![All five services report healthy after the retry.](evidence/service-health.png)

*Figure 1. All five services report healthy after the retry.*

## The limit of a successful sign-in

I changed the default administrator password, restricted the tunnel to the local machine and checked the ordinary User role in MISP 3.0.1. Figure 2 shows the available markings. Selecting a handling label gave me no evidence of what another organisation could read. For example, a client at risk could receive a necessary warning under TLP:AMBER. Under TLP:AMBER+STRICT, I would first need permission to share outside my organisation.

![The local selector shows the five enabled TLP markings.](evidence/tag-selection.png)

*Figure 2. The local selector shows the five enabled TLP markings.*

## Proposed access test

A repeatable API check could compare the same harmless event from two ordinary accounts. The owner should see it. The second organisation should see neither a listing nor the event itself. I have yet to run this test. If both requests failed, I could be looking at a broken account. The owner’s successful request is therefore a necessary control.

## Service checks and handling rules

I compared the status capture with the application response and database counts. I then checked which Traffic Light Protocol markings appeared in the tag selector and matched their intended audiences to FIRST guidance.

## Observed deployment results

| Evidence | Result | Scope |
| :--- | :--- | :--- |
| Container status | 5 healthy | After retry only |
| Sign-in page | HTTP 200 | Page reachable |
| Database | 148 galaxies | Context for events |
| Database | 185 taxonomies | Classification vocabularies |
| TLP selector | 5 of 8 entries | Enabled markings |

[Download this table as CSV](evidence/observations.csv)

## Audience permitted by each active marking

| Marking | Permitted audience |
| :--- | :--- |
| TLP:RED | Original individual recipients only |
| TLP:AMBER+STRICT | People who need the information within the recipient’s organisation |
| TLP:AMBER | The organisation and its clients on a protective need-to-know basis |
| TLP:GREEN | The relevant community through private channels |
| TLP:CLEAR | Anyone, subject to copyright rules |

[Download this table as CSV](evidence/assessment.csv)

Before extending access beyond this lab, I recommend verifying TLS certificate validation and restoring a protected backup into an isolated instance. Both checks remain outstanding.

## Evidence and references

Local Docker status output, MISP user view, database counts and tag selector.

- [MISP Project. Docker deployment](https://github.com/MISP/misp-docker)
- [MISP Project. Taxonomies](https://github.com/MISP/misp-taxonomies)
- [FIRST. Traffic Light Protocol 2.0](https://www.first.org/tlp/)

---

[← W08](../Workshop-08-Wazuh-Detection/README.md) · [Portfolio index](../README.md) · [W10 →](../Workshop-10-MISP-Intelligence/README.md)
