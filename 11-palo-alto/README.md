# Palo Alto Networks and PAN-OS fundamentals

Self-paced firewall fundamentals and certification preparation. The first week builds a working PAN-OS mental model; the next 30 days prepare for the Palo Alto Networks Certified Network Security Professional exam using the current official learning path and exam blueprint. Plan on 45–90 minutes a day, including hands-on practice.

Create one lab note per session with [TEMPLATE.md](../TEMPLATE.md). Use a Palo Alto Networks VM-Series evaluation or authorized lab when available. If you do not have a firewall image, complete the topology, policy reasoning, packet-flow tracing, and troubleshooting exercises on paper; never expose a lab firewall to an untrusted network.

## 7-day PAN-OS fundamentals roadmap

| Day | Focus | Hands-on lab and evidence |
|---|---|---|
| 1 | NGFW concepts, management vs. dataplane, PAN-OS navigation, commit workflow | Inspect the dashboard and device state. Identify management access, active configuration, candidate configuration, and commit history. Save a baseline note and diagram. |
| 2 | Interfaces and addressing | Configure or diagram a management interface and two data interfaces (outside and inside). Assign IPs, check link state, and record interface mode, virtual router, and security zone assignments. |
| 3 | Zones and Virtual Routers | Create `trust` and `untrust` zones and a virtual router. Add connected routes; add a default route toward the lab upstream. Verify route lookup and explain how zones and routing are separate decisions. |
| 4 | Security Policies and App-ID | Add a least-privilege outbound rule for a test client, using source/destination zones, address objects, application, service, action, and logging. Test an allowed app and a denied app; inspect Traffic logs and rule hit counts. |
| 5 | Source NAT and packet flow | Add source NAT for the inside client to reach the lab upstream. Trace ingress zone, route lookup, policy match, NAT, and egress. Compare pre-NAT and post-NAT fields in the logs. |
| 6 | Troubleshooting workflow | Break one item at a time: interface state, route, zone, policy order, NAT, then DNS/application. Use logs and CLI checks to isolate the fault, fix it, and record the evidence. |
| 7 | Review and rebuild | From a clean candidate configuration, recreate the minimum topology. Demonstrate client reachability, expected denial, correct App-ID rule match, and useful logs. Explain each decision without relying on notes. |

## 30-day certification preparation plan

Primary target: **Palo Alto Networks Certified Network Security Professional**. This certification covers the network security product portfolio and entry-level maintenance, configuration, installation, and deployment. Follow the current official exam blueprint and digital learning path; product names, exam scope, and availability can change. The PAN-OS work in week one is a practical foundation, not a substitute for the full blueprint.

| Days | Study and practice | Checkpoint |
|---|---|---|
| 1–3 | Read the current Network Security Professional exam description and blueprint. Map each objective to a lesson, lab, or official course. Take a baseline self-check and mark gaps. | Every objective has a source and status: green, amber, or red. |
| 4–7 | Complete the 7-day PAN-OS fundamentals roadmap above. Review interfaces, zones, virtual routers, routing, NAT, security policies, App-ID, logging, and commit behavior. | Rebuild and explain the lab from a clean state. |
| 8–12 | Study official Network Security Professional learning-path modules for Palo Alto Networks network security architecture, product roles, deployment, administration, and operations. | Write a one-page map of products, use cases, and where policy and telemetry are managed. |
| 13–17 | Continue the official path and map each blueprint objective to notes. Practise lifecycle tasks: inspect state, make a scoped change, commit, validate, and roll back safely in the lab. | Explain the configuration and operational lifecycle for each studied feature. |
| 18–21 | Review networking and security foundations that appear in the blueprint: traffic flow, segmentation, identity, threat prevention, and security operations concepts. Use official materials to resolve scope-specific details. | Revisit all amber and red objectives; demonstrate the lab without notes. |
| 22–25 | Targeted review of weak areas. For firewall topics, repeat policy matching, App-ID, NAT, route selection, logs, and fault isolation. For broader portfolio topics, use the relevant official learning-path modules. | For each missed question, explain why the right answer fits and why the closest distractor does not. |
| 26–28 | Take timed practice from legitimate, current sources; review every miss. Do not use exam dumps. Recheck blueprint changes and exam logistics on official pages. | Meet your chosen readiness threshold on two separate timed attempts and explain the misses. |
| 29 | Light review of notes and objective checklist. Confirm exam version, registration, identification, and delivery requirements with the official provider. | No red objectives; remaining amber items have a short review plan. |
| 30 | Sit the exam if ready, or use the day for a final gap review and schedule only after readiness is demonstrated. | Record outcome, weak domains, and next study steps. |

### Certification options

- **Cybersecurity Apprentice** — entry-level option for foundational cybersecurity, networking, endpoint security, security operations, network security, cloud security, and identity security knowledge. Choose this first if you are new to cybersecurity or want a broad introductory credential. Use its own current blueprint and learning path; this module’s PAN-OS labs are supplementary.
- **Network Security Professional** — portfolio-wide network security option covering product use cases and entry-level installation, deployment, configuration, and operations. Choose this for a networking/security path and use its current official blueprint as the 30-day plan’s authority.
- The credentials have different scopes. Check the current official certification pages for prerequisites, exam format, price, availability, and renewal rules before booking.

## Hands-on lab checklist

- [ ] Draw the topology, IP plan, zones, and intended traffic flows before configuration.
- [ ] Identify management plane access separately from dataplane interfaces.
- [ ] Configure or document inside and outside interfaces and verify their state.
- [ ] Associate interfaces with zones and a virtual router; verify connected and default routes.
- [ ] Create address and service objects with clear names and narrow scope.
- [ ] Build an ordered security policy using App-ID and explicit logging; verify allow and deny behavior.
- [ ] Configure source NAT for the lab client and verify translated traffic in logs.
- [ ] Run one negative test for each: interface, route, zone, security rule, NAT, and name resolution.
- [ ] Use Traffic logs, rule hit counts, route lookup, and CLI diagnostics to capture evidence.
- [ ] Save a known-good configuration and document a safe rollback or restore point.

## Progress checklist

- [ ] Seven fundamentals days completed; lab rebuilt once without notes.
- [ ] Current Network Security Professional blueprint reviewed and every objective mapped.
- [ ] Official digital learning path completed for the selected certification.
- [ ] All objectives marked green, amber, or red; no red objectives remain before booking.
- [ ] Two timed practice attempts meet the readiness threshold; all missed items reviewed.
- [ ] Exam version, logistics, and current policies verified on the official certification site.

## Materials

The full resource list is in [RESOURCES.md](../RESOURCES.md).

- [Palo Alto Networks: official digital learning and certification portal](https://learn.paloaltonetworks.com/)
- [Palo Alto Networks: Cybersecurity Apprentice](https://www.paloaltonetworks.com/services/education/panw-cybersecurity-apprentice)
- [Palo Alto Networks: Network Security Professional](https://www.paloaltonetworks.com/services/education/palo-alto-networks-netsec-professional)
- [Palo Alto Networks: certification catalog](https://www.paloaltonetworks.com/services/education/certification)
- [Palo Alto Networks LIVEcommunity: getting started firewall series](https://live.paloaltonetworks.com/t5/community-blogs/getting-started-palo-alto-networks-firewall-series/ba-p/67707)
- [YouTube: PAN-OS learning resource 1](https://www.youtube.com/watch?v=NYz_ZIzHpF0)
- [YouTube: PAN-OS learning resource 2](https://www.youtube.com/watch?v=4V6bScNtyGY)
- [YouTube: PAN-OS learning resource 3](https://www.youtube.com/watch?v=YvvpypJCEkc)
