# Enterprise IT Infrastructure Administration

My study notebook for the Ingress Academy course: Windows Server, Exchange, Veeam, Configuration Manager (SCCM) and VMware vSphere. The course runs 20 weeks, from 25 December 2026 to 13 May 2027, with ITIL Foundation Version 5 alongside it.

## Study hub

- **Website:** [ramazan-ryu.github.io/Enterprise_IT_Infrastructure_Administration](https://ramazan-ryu.github.io/Enterprise_IT_Infrastructure_Administration/). Opens in any browser and saves progress in that browser. The AI teacher doesn't work here.
- **With the AI teacher:** [claude.ai/artifact/3wfYL8vJC8VCX1i8UqGuts](https://claude.ai/artifact/3wfYL8vJC8VCX1i8UqGuts). Needs a Claude sign-in; progress syncs to the Claude account.
- **Source:** [hub/dist/index.html](hub/dist/index.html) is the built page that the website serves.

The hub has 84 lessons, each with a lab task and a deep dive. A deep dive covers how the topic works, the key commands, how to prove the lab works, common failures, interview questions and English → Russian terms. The hub also holds my timeline, weekly plan and resource library.

The interface switches between English, Russian, French, German and Italian (menu at the top of the navigation bar). Lessons and deep dives stay in English, the language of the exams; the teacher answers in the language you choose.

To change the hub, edit `hub/src/` (interface text is in `hub/src/i18n.js`) and rebuild:

```bash
python3 hub/build.py   # writes hub/dist/index.html
```

## Study materials

[RESOURCES.md](RESOURCES.md) lists all 212 links from the hub (videos, courses, docs, labs and exams) by area, with cost and **(RU)** for Russian material. It starts with the current changes to check, such as Exchange end of support and ITIL Version 5. Each module folder's README also lists the materials for each lesson. Supplementary channels are grouped by topic, with cloud, automation, DevOps, monitoring, cyber defense and AI available for later study.

## Lab notes

One folder per module. Each folder's README lists its lessons and lab tasks. Write one note per lab with [TEMPLATE.md](TEMPLATE.md), and push at least one note a week.

| Folder | Module | When | Lessons |
|---|---|---|---|
| [00-prework](00-prework/) | Before day one | 21–24 December, after your CCNA exam | 4 |
| [01-networking](01-networking/) | Networking essentials | Course weeks 1–2 | 6 |
| [02-ad-gpo](02-ad-gpo/) | Active Directory and Group Policy | Course weeks 3–4 | 3 |
| [03-iis-ca-trusts](03-iis-ca-trusts/) | IIS, certificates and advanced AD | Course weeks 5–6 | 4 |
| [04-files-rds-wsus-wds](04-files-rds-wsus-wds/) | File services, RDS, WSUS and WDS | Course weeks 7–8 | 6 |
| [05-exchange](05-exchange/) | Exchange Server and Microsoft 365 | Course weeks 9–12 | 18 |
| [06-veeam](06-veeam/) | Veeam backup and recovery | Course weeks 13–14 | 10 |
| [07-configmgr](07-configmgr/) | Configuration Manager (SCCM) | Course weeks 15–16 | 9 |
| [08-vmware](08-vmware/) | VMware vSphere | Course weeks 17–20 | 16 |
| [09-capstone](09-capstone/) | Capstone and certification | Week 20 and after, from May 2027 | 3 |
| [10-itil](10-itil/) | ITIL Foundation (Version 5) | Parallel track, about 5 weeks, starting after CCNA | 5 |
| [11-palo-alto](11-palo-alto/) | Palo Alto Networks and PAN-OS fundamentals | Self-paced: 7-day fundamentals roadmap, then 30-day certification preparation | 7 + 30 days |

## Plan

| Dates | What |
|---|---|
| Done | CompTIA A+: 4 months of preparation, passed |
| Done | CompTIA Security+: 4.5–5 months with Dion Training (course, practice tests and the book), passed |
| Done | IT Specialist – Networking (Certiport, through [Pearson VUE](https://www.pearsonvue.com/us/en/test-takers.html)): 1 month of preparation, passed |
| Done | RHCSA (EX200): passed on 14 Dec 2026 with 253/300, after 3 months of study and 1 month of final review |
| 20 Dec 2026 | CCNA exam |
| 21–24 Dec 2026 | Pre-work: lab host, subnetting, PowerShell, this notebook |
| 25 Dec 2026 – 13 May 2027 | Course: classes Wed 19:00–21:00 and Sat 10:00–12:00 |
| From Jan 2027 | ITIL Foundation Version 5, 2–3 sessions of 45 minutes a week. Book the exam after scoring 32/40 or better twice. |
| May 2027 | Capstone, then decide on AZ-802 and my next path |
| After the course | ISACA CISA (about 3 months); CISM later, once I work in security management |
| Then | Hack The Box CPTS through the Penetration Tester path (about 4–6 months) with PortSwigger Web Security Academy labs alongside, then OSCP+ if job ads ask for it |

## Rules for this repository

- Never commit passwords, keys, `.pfx` files, LAPS output or VM disks. `.gitignore` blocks the common ones.
- Proof means command output or a screenshot, not "it worked".
