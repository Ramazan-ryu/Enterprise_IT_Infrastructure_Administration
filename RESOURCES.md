# Study materials

All 212 resources from the [study hub](https://ramazan-ryu.github.io/Enterprise_IT_Infrastructure_Administration/hub/dist/), grouped by area. **(RU)** marks Russian-language material. Each module folder's README lists the materials for each lesson.

Budget rule: use the free material first, then buy at most one course under $25. Check the provider's page for the current price before paying.

## Check these first

- **Security+ has a new version.** CompTIA launched Security+ V8 (SY0-801) on 17 November 2026, and the English SY0-701 exam can be booked until 11 June 2027. Your SY0-701 pass stays valid for three years from your exam date. Renew it with CompTIA continuing education, or by passing a higher CompTIA certification such as CySA+. [Source](https://www.comptia.org/en/certifications/security/v8/)
- **Exchange 2016 and 2019 are out of support.** Both left support on 14 October 2025. The current version is Exchange Server Subscription Edition (SE), and 2019 CU14 or CU15 can upgrade in place to SE. Learn the course's 2016 to 2019 migration, then practise 2019 to SE. Never expose an out-of-support Exchange lab to the internet. [Source](https://learn.microsoft.com/en-us/troubleshoot/exchange/administration/exchange-2019-2016-end-of-support)
- **Start with ITIL Version 5.** PeopleCert plans to retire the ITIL 4 modules on 31 December 2027, so a new candidate should start with ITIL Foundation (Version 5). The exam isn't offered in Russian, and ITIL 4 question banks aren't valid practice for Version 5. [Source](https://www.peoplecert.org/browse-certifications/it-governance-and-service-management/ITIL-1/itil-5-foundation-version-50-4154)
- **Older videos show older menus.** Many good Russian videos cover Server 2012–2019, SCCM 2012 or Veeam 11. Use them for concepts, then follow current Microsoft Learn, Broadcom or Veeam docs for exact steps. [Source](https://learn.microsoft.com/ru-ru/windows-server/identity/ad-ds/deploy/ad-ds-deployment)
- **AZ-800 and AZ-801 retire.** Both exams retire on 30 September 2026. Microsoft's replacement is AZ-802 for the Windows Server Administrator Associate credential. Check the current exam page before booking. [Source](https://learn.microsoft.com/en-us/credentials/certifications/windows-server-administrator-associate/)
- **WSUS is deprecated, not dead.** Microsoft stopped adding features to WSUS but still ships it in Windows Server 2025, and many companies run it. Learn it, and learn how Intune, Windows Autopatch and Configuration Manager replace it. [Source](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/get-started/windows-server-update-services-wsus)
- **Free ESXi is back, with limits.** Broadcom brought back a free ESXi with 8.0 Update 3e: up to 2 physical CPUs and 8 vCPUs per VM, no vCenter and no support. The download needs a Broadcom account. [Source](https://knowledge.broadcom.com/external/article/399823)
- **Veeam certification moved.** Veeam University's free tier gives onboarding courses and certificates, but the exam requires the paid course. Veeam's site says VMCE was replaced by VMCE+ in 2026, so confirm before paying. [Source](https://www.veeam.com/support/training/veeam-university.html)
- **PPTP is broken.** Learn PPTP for exam questions only. In production use IKEv2, SSTP or a modern VPN such as WireGuard or OpenVPN. [Source](https://learn.microsoft.com/en-us/windows-server/remote/remote-access/remote-access)
- **Product names changed.** Office 365 is now Microsoft 365, Azure AD is Microsoft Entra ID, Azure AD Connect is Entra Connect, and SCCM is Configuration Manager. Use the new names in interviews. [Source](https://learn.microsoft.com/en-us/microsoft-365/)
- **Deployment is moving away from WDS and MDT.** Microsoft is steering OS deployment toward Configuration Manager task sequences and Windows Autopilot. Learn the course tools, then check their current support status. [Source](https://learn.microsoft.com/en-us/windows/deployment/)
- **VMware Workstation Pro is free.** Broadcom made Workstation Pro free, so it is the easiest way to run nested ESXi and the whole lab on one PC. [Source](https://williamlam.com)

## Contents

The video channels are supplementary references. Finish CCNA first; choose additional cloud, DevOps, security and AI material only when the relevant track begins.

- [CompTIA A+ (passed)](#comptia-a-passed)
- [CompTIA Security+ (passed)](#comptia-security-passed)
- [IT Specialist – Networking (passed)](#it-specialist--networking-passed)
- [RHCSA (passed)](#rhcsa-passed)
- [Booking exams and keeping certifications active](#booking-exams-and-keeping-certifications-active)
- [Next: audit and security management (CISA, CISM)](#next-audit-and-security-management-cisa-cism)
- [Next: hands-on hacking (Hack The Box, PortSwigger, OSCP)](#next-hands-on-hacking-hack-the-box-portswigger-oscp)
- [Networking](#networking)
- [Palo Alto Networks and PAN-OS](#palo-alto-networks-and-pan-os)
- [Windows Server and Active Directory](#windows-server-and-active-directory)
- [Exchange and Microsoft 365](#exchange-and-microsoft-365)
- [Veeam](#veeam)
- [Configuration Manager](#configuration-manager)
- [VMware](#vmware)
- [Security labs: TryHackMe and Hack The Box](#security-labs-tryhackme-and-hack-the-box)
- [ITIL service management](#itil-service-management)
- [General](#general)
- [IT support](#it-support)
- [Linux administration](#linux-administration)
- [Identity and access](#identity-and-access)
- [Next: cloud infrastructure](#next-cloud-infrastructure)
- [Automation and scripting](#automation-and-scripting)
- [Next: DevOps and Kubernetes](#next-devops-and-kubernetes)
- [Next: monitoring and observability](#next-monitoring-and-observability)
- [Next: cyber defense](#next-cyber-defense)
- [Optional: AI and agentic systems](#optional-ai-and-agentic-systems)

## CompTIA A+ (passed)

| Resource | Type | Cost |
|---|---|---|
| [CompTIA A+ Core 1 and Core 2 (V15: 220-1201 and 220-1202): official page and objectives](https://www.comptia.org/en/certifications/a/core-1-and-2-v15/) — Exam objectives, format and price. Core 1 and Core 2 must both come from the same version. | Cert | Exam fee |
| [Dion Training: A+ 220-1201 course and practice exams](https://www.diontraining.com/products/comptia-a-220-1201-full-course-practice-exams) — Video course, the official CompTIA study guide and over 600 practice questions. | Course | Paid |
| [Professor Messer: what changed from 220-1101 to 220-1201](https://www.professormesser.com/free-a-plus-training/a-plus-articles/differences-between-220-1101-and-220-1201/) — Most Core 1 objectives carried over. Read this to see exactly which topics are new. | Docs | Free |
| [CompTIA A+ на русском: YouTube search](https://www.youtube.com/results?search_query=CompTIA+A%2B+на+русском) (RU) — Russian explanations of the same topics. Check the exam code in the video title. | Video | Free |
| [PowerCert Animated Videos: hardware and networking explained visually](https://www.youtube.com/@PowerCertAnimatedVideos) — Short animated explainers on RAID, ports, cables, DNS and DHCP. Good for fast revision. | Video | Free |
| [Professor Messer: free A+ 220-1201 (Core 1) video course](https://www.professormesser.com/free-a-plus-training/220-1201/220-1201-video/220-1201-training-course/) — Hardware, mobile devices, networking, virtualisation and cloud, and hardware troubleshooting. | Video | Free |
| [Professor Messer: free A+ 220-1202 (Core 2) video course](https://www.professormesser.com/free-a-plus-training/220-1202/220-1202-video/220-1202-training-course/) — Operating systems, security, software troubleshooting and operational procedures. | Video | Free |

## CompTIA Security+ (passed)

| Resource | Type | Cost |
|---|---|---|
| [CompTIA Security+ V8 (SY0-801): official page](https://www.comptia.org/en/certifications/security/v8/) — Launched on 17 November 2026. The English SY0-701 exam can be taken until 11 June 2027. | Cert | Exam fee |
| [Dion Training: Security+ SY0-701 complete course](https://www.diontraining.com/products/comptia-security-sy0-701) — The course you used: videos, labs, practice exams with PBQs and the official study guide. | Course | Paid |
| [Udemy: Jason Dion's Security+ complete course](https://www.udemy.com/course/securityplus/) — The same instructor on Udemy. Buy it only in a sale, and check the exam code on the page. | Course | Paid |
| [Dion Training: free Security+ study plan, study guide and PBQ pack](https://www.diontraining.com/pages/security-plus-downloadable-resources) — Free downloads: a study guide, 30- and 60-day study plans and a mini pack of performance-based questions. | Docs | Free |
| [Dion Training: what changes in SY0-801](https://www.diontraining.com/blogs/news/comptia-security-sy0-801-what-we-know-about-the-new-exam) — How SY0-801 differs from SY0-701. Useful before CySA+ or when you renew. | Docs | Free |
| [CompTIA Security+ на русском: YouTube search](https://www.youtube.com/results?search_query=CompTIA+Security%2B+на+русском) (RU) — Russian explanations of the same domains. | Video | Free |
| [Professor Messer: free Security+ SY0-701 video course](https://www.professormesser.com/security-plus/sy0-701/sy0-701-video/sy0-701-comptia-security-plus-course/) — A complete free course. Good for refreshing one domain before the AD, GPO and CA lessons. | Video | Free |

## IT Specialist – Networking (passed)

| Resource | Type | Cost |
|---|---|---|
| [Certiport: IT Specialist certifications](https://certiport.pearsonvue.com/Certifications/ITSpecialist/Certification/Overview) — All IT Specialist exams in one place: Networking, Network Security, Cybersecurity, Device Configuration and more. | Cert | Exam fee |
| [Credly: IT Technical Support Specialist pathway badge](https://www.credly.com/org/certiport/badge/it-technical-support-specialist) — What the Certiport support pathway badge requires and which exams count toward it. | Docs | Free |
| [IT Specialist – Network Security: exam objectives (PDF)](https://cdn.shopify.com/s/files/1/2243/5101/files/ITS_OD_102_Network_Security_1.pdf) — A natural next step after Networking and Security+, if you want one more short exam. | Docs | Free |
| [IT Specialist – Networking: exam objectives (PDF)](https://cdn.shopify.com/s/files/1/2243/5101/files/ITS_OD_101_Networking_d0e598de-764d-4587-8690-cb421c3f3f45.pdf) — Network concepts, cloud and virtualisation, hardware, wireless, network services and troubleshooting tools. | Docs | Free |
| [Pearson VUE: IT Specialist program](https://www.pearsonvue.com/us/en/itspecialist.html) — Program overview. Since 18 June 2025 these certifications expire five years after you pass. | Docs | Free |

## RHCSA (passed)

| Resource | Type | Cost |
|---|---|---|
| [Red Hat EX200 (RHCSA): exam page and objectives](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam) — A hands-on exam on RHEL 10. You passed it on 14 December 2026. Red Hat counts the certification as current for three years. | Cert | Exam fee |
| [Sander van Vugt: Red Hat RHCSA 10 Cert Guide (EX200)](https://www.informit.com/store/red-hat-rhcsa-10-cert-guide-ex200-9780135576618) — The standard RHCSA book, updated for RHEL 10. | Docs | Paid |
| [My RHCSA practice environment (GitHub)](https://github.com/Ramazan-ryu/RHCSA-web-env-1.2) — Your own browser-based RHCSA practice environment with mock exams, the one you prepared with before passing on 14 December 2026. | Lab | Free |
| [Red Hat Developer: free RHEL subscription](https://developers.redhat.com/products/rhel/download) — Real RHEL for your practice VMs, free for individual developers. | Lab | Free |
| [Adil Akhundov: RHCSA exam information (video)](https://drive.google.com/file/d/1vCQBU5p6pF3eIYiyZIt1tpvHIudroTYU/view) — A video about the RHCSA exam, shared on Google Drive. Handy to pass on to classmates preparing for EX200. | Video | Free |
| [Ingress Academy: RHCSA course (YouTube playlist)](https://www.youtube.com/playlist?list=PLSWv6I5x7EZgKGLymUzacoWRj-Q_ohIg7) — 24 videos from Ingress Academy, the academy that runs your infrastructure course. Good for revising managing software and running systems, your two weakest exam areas. | Video | Free |
| [RHCSA на русском: YouTube search](https://www.youtube.com/results?search_query=RHCSA+EX200+на+русском) (RU) — Russian explanations. Check that the video covers RHEL 9 or 10. | Video | Free |

## Booking exams and keeping certifications active

| Resource | Type | Cost |
|---|---|---|
| [Pearson VUE: book a Cisco exam (CCNA)](https://www.pearsonvue.com/us/en/cisco.html) — Book or reschedule your CCNA 200-301 attempt. | Cert | Exam fee |
| [Pearson VUE: book a CompTIA exam](https://www.pearsonvue.com/us/en/comptia.html) — Where you booked A+ and Security+; later also CySA+ or Network+. | Cert | Exam fee |
| [CompTIA: keep your certifications active](https://www.comptia.org/en/certifications/continuing-education/) — A+ and Security+ last three years. Renew with CE activities or by passing a higher CompTIA exam. | Docs | Free |
| [Credly: your digital certification badges](https://www.credly.com/) — Collect your CompTIA, Certiport and Red Hat badges and share them on LinkedIn. | Docs | Free |
| [Pearson VUE: test-taker guide](https://www.pearsonvue.com/us/en/test-takers.html) — Booking, rescheduling, ID rules and online exams for every Pearson VUE test. | Docs | Free |

## Next: audit and security management (CISA, CISM)

| Resource | Type | Cost |
|---|---|---|
| [ISACA CISA: Certified Information Systems Auditor](https://www.isaca.org/credentialing/cisa) — Audit, control and assurance of IT systems. The certificate needs five years of experience, but you can pass the exam first. | Cert | Exam fee |
| [ISACA CISM: Certified Information Security Manager](https://www.isaca.org/credentialing/cism) — Security governance, risk, programme and incident management. Needs five years of experience across at least three of the four domains. | Cert | Exam fee |
| [ISACA: how to get CISA certified](https://www.isaca.org/credentialing/cisa/get-cisa-certified) — The experience rules and the US$50 application fee after you pass. Apply within five years of your exam. | Docs | Free |
| [ISACA: how to get CISM certified](https://www.isaca.org/credentialing/cism/get-cism-certified) — Requirements and application steps after you pass the exam. | Docs | Free |
| [ISACA: new CISM exam content outline (from 3 November 2026)](https://www.isaca.org/about-us/newsroom/press-releases/2026/isaca-updates-cism-exam-content-outline-factoring-in-todays-technologies-security-responsibilities) — What changed in the new exam. Buy only study material written for the new outline. | Docs | Free |
| [CISA и CISM на русском: YouTube search](https://www.youtube.com/results?search_query=ISACA+CISA+CISM+на+русском) (RU) — Russian explanations of audit and security governance concepts. | Video | Free |

## Next: hands-on hacking (Hack The Box, PortSwigger, OSCP)

| Resource | Type | Cost |
|---|---|---|
| [Burp Suite Certified Practitioner (BSCP)](https://portswigger.net/web-security/certification) — A four-hour practical web exam on two vulnerable apps. Needs Burp Suite Professional. | Cert | Exam fee |
| [HTB Certified Penetration Testing Specialist (CPTS)](https://academy.hackthebox.com/preview/certifications/htb-certified-penetration-testing-specialist) — A hands-on exam in a corporate network with Active Directory, ending in a professional pentest report. | Cert | Exam fee |
| [OffSec PEN-200 and OSCP+](https://www.offsec.com/courses/pen-200/) — The OSCP+ course and exam. OSCP+ expires three years after you earn it, so time it for a job search. | Cert | Paid |
| [HTB Academy: Penetration Tester job role path](https://academy.hackthebox.com/path/preview/penetration-tester) — The path you finish before the CPTS exam: recon, web attacks, privilege escalation and Active Directory. | Course | Subscription |
| [PortSwigger: Web Security Academy learning paths](https://portswigger.net/web-security/learning-paths) — Guided order through the topics: start with SQL injection, authentication and access control. | Course | Free |
| [0xdf: Hack The Box write-ups](https://0xdf.gitlab.io/) — Detailed written walkthroughs of retired machines, good for OSCP-style practice. | Docs | Free |
| [Hack The Box: introducing the CPTS exam](https://www.hackthebox.com/blog/certified-penetration-testing-specialist-cpts) — Hack The Box's own explanation of what CPTS tests and who it is for. | Docs | Free |
| [Burp Suite Community Edition (download)](https://portswigger.net/burp/communitydownload) — The free proxy you use for the labs. Run it only against labs and targets you are allowed to test. | Lab | Free |
| [PortSwigger Web Security Academy](https://portswigger.net/web-security) — Free interactive labs on every major web vulnerability, from the makers of Burp Suite. | Lab | Free |
| [PortSwigger: all labs, by difficulty](https://portswigger.net/web-security/all-labs) — Every lab in one list, from Apprentice to Expert. Aim to clear all Apprentice and most Practitioner labs. | Lab | Free |
| [IppSec: Hack The Box machine walkthroughs](https://www.youtube.com/@ippsec) — Videos on retired HTB machines. Try the box yourself first, then watch how he works through it. | Video | Free |
| [OSCP и Hack The Box на русском: YouTube search](https://www.youtube.com/results?search_query=OSCP+Hack+The+Box+на+русском) (RU) — Russian walkthroughs and exam experiences. | Video | Free |

## Palo Alto Networks and PAN-OS

| Resource | Type | Cost |
|---|---|---|
| [Palo Alto Networks: Cybersecurity Apprentice](https://www.paloaltonetworks.com/services/education/panw-cybersecurity-apprentice) — Foundational option for people entering or transitioning into cybersecurity; check the current exam blueprint and learning path. | Cert | Exam fee |
| [Palo Alto Networks: Network Security Professional](https://www.paloaltonetworks.com/services/education/palo-alto-networks-netsec-professional) — Portfolio-wide network security certification covering product use cases and entry-level deployment and operations; use its current blueprint to guide preparation. | Cert | Exam fee |
| [Palo Alto Networks: certification catalog](https://www.paloaltonetworks.com/services/education/certification) — Current certification paths, blueprints, and program information. | Docs | Free |
| [Palo Alto Networks: digital learning portal](https://learn.paloaltonetworks.com/) — Official self-paced learning and certification preparation. | Course | Free / account |
| [Palo Alto Networks LIVEcommunity: getting started firewall series](https://live.paloaltonetworks.com/t5/community-blogs/getting-started-palo-alto-networks-firewall-series/ba-p/67707) — Community walkthrough series for firewall fundamentals. | Docs | Free |
| [YouTube: Palo Alto Networks learning resource 1](https://www.youtube.com/watch?v=NYz_ZIzHpF0) | Video | Free |
| [YouTube: Palo Alto Networks learning resource 2](https://www.youtube.com/watch?v=4V6bScNtyGY) | Video | Free |
| [YouTube: Palo Alto Networks learning resource 3](https://www.youtube.com/watch?v=YvvpypJCEkc) | Video | Free |

## Networking

| Resource | Type | Cost |
|---|---|---|
| [Cisco CCNA 200-301 certification](https://www.cisco.com/c/en/us/training-events/training-certifications/certifications/associate/ccna.html) | Cert | Exam fee |
| [Cisco CCNA exam topics v1.1 (official blueprint)](https://learningnetwork.cisco.com/s/ccna-exam-topics) | Cert | Free |
| [Cisco Networking Academy Azerbaijan: Networking Basics](https://www.netacad.az/en/networking-basics/) | Course | Free |
| [Cisco Networking Academy courses](https://www.netacad.com) | Course | Free |
| [Cisco Skills for All: free networking courses](https://skillsforall.com/) | Course | Free |
| [Udemy: Jeremy's IT Lab CCNA with practice exams](https://www.udemy.com/course/ccna-jitl/) | Course | Paid |
| [Practical Networking: subnetting and packet travel](https://www.practicalnetworking.net) | Docs | Free |
| [Cisco Packet Tracer](https://www.netacad.com/cisco-packet-tracer) | Lab | Free |
| [OPNsense: free router and firewall for your lab](https://opnsense.org) | Lab | Free |
| [SubnettingPractice.com: daily drills](https://subnettingpractice.com) | Lab | Free |
| [Wireshark](https://www.wireshark.org) | Lab | Free |
| [CCNA 200-301 на русском: YouTube search](https://www.youtube.com/results?search_query=CCNA+200-301+на+русском) (RU) | Video | Free |
| [David Bombal: networking and labs](https://www.youtube.com/@davidbombal) | Video | Free |
| [Jeremy's IT Lab: CCNA 200-301 playlist (v1.1)](https://www.youtube.com/playlist?list=PLxbwE86jKRgMpuZuLBivzlM8s2Dk5lXBQ) | Video | Free |
| [Jeremy's IT Lab: free CCNA course and Packet Tracer labs](https://www.youtube.com/@JeremysITLab) | Video | Free |
| [NetworkChuck: networking explained](https://www.youtube.com/@NetworkChuck) | Video | Free |
| [Professor Messer: Network+ training](https://www.professormesser.com) | Video | Free |

## Windows Server and Active Directory

| Resource | Type | Cost |
|---|---|---|
| [AZ-802 exam page and skills measured](https://learn.microsoft.com/en-us/credentials/certifications/exams/az-802/) | Cert | Exam fee |
| [Windows Server Administrator Associate (AZ-802)](https://learn.microsoft.com/en-us/credentials/certifications/windows-server-administrator-associate/) | Cert | Exam fee |
| [CBT Nuggets: AD Administration for Server 2025](https://www.cbtnuggets.com/it-training/microsoft-windows-server/active-directory-administration) | Course | Paid |
| [Coursera: Windows Server 2025 Administration Fundamentals](https://www.coursera.org/specializations/packt-windows-server-2025-administration-fundamentals) | Course | Paid or audit |
| [Coursera: Windows Server 2025 hands-on labs](https://www.coursera.org/learn/packt-windows-server-2025-admin-hands-on-labs-44omo) | Course | Paid or audit |
| [Microsoft Learn module: Implement and manage AD CS](https://learn.microsoft.com/en-us/training/modules/implement-manage-active-directory-certificate-services/) | Course | Free |
| [Microsoft Learn path: Active Directory Domain Services](https://learn.microsoft.com/en-us/training/paths/active-directory-domain-services/) | Course | Free |
| [Microsoft Learn path: Administer IIS](https://learn.microsoft.com/en-us/training/paths/administer-internet-information-services/) | Course | Free |
| [Microsoft Learn path: Secure Windows Server infrastructure](https://learn.microsoft.com/en-us/training/paths/secure-windows-server-infrastructure/) | Course | Free |
| [Microsoft Learn path: Windows Server network infrastructure](https://learn.microsoft.com/en-us/training/paths/windows-server-network-infrastructure/) | Course | Free |
| [Microsoft Learn RU: Secure Windows Server infrastructure](https://learn.microsoft.com/ru-ru/training/paths/secure-windows-server-infrastructure/) (RU) | Course | Free |
| [Udemy (Russian): Windows Server and Active Directory](https://www.udemy.com/course/windows-server-active-directory/) (RU) | Course | Paid |
| [Udemy: Active Directory on Windows Server 2025, Hands-On Labs](https://www.udemy.com/course/active-directory-on-windows-server-2025-hands-on-labs/) | Course | Paid |
| [Udemy: Windows Server 2022 Administration](https://www.udemy.com/course/windows-server-2022-administration-d/) | Course | Paid |
| [Udemy: Windows Server 2025 Beginners Guide and Labs](https://www.udemy.com/course/windows-server-2025-beginners-guide/) | Course | Paid |
| [AZ-802 study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-802) | Docs | Free |
| [Microsoft Learn RU: AD Certificate Services overview](https://learn.microsoft.com/ru-ru/windows-server/identity/ad-cs/active-directory-certificate-services-overview) (RU) | Docs | Free |
| [Microsoft Learn RU: AD DS deployment](https://learn.microsoft.com/ru-ru/windows-server/identity/ad-ds/deploy/ad-ds-deployment) (RU) | Docs | Free |
| [Microsoft Learn RU: Deploy WSUS](https://learn.microsoft.com/ru-ru/windows-server/administration/windows-server-update-services/deploy/deploy-windows-server-update-services) (RU) | Docs | Free |
| [Microsoft Learn RU: DHCP server quickstart](https://learn.microsoft.com/ru-ru/windows-server/networking/technologies/dhcp/quickstart-install-configure-dhcp-server) (RU) | Docs | Free |
| [Microsoft Learn RU: DNS and AD DS](https://learn.microsoft.com/ru-ru/windows-server/identity/ad-ds/plan/dns-and-ad-ds) (RU) | Docs | Free |
| [Microsoft Learn RU: DNS server quickstart](https://learn.microsoft.com/ru-ru/windows-server/networking/dns/quickstart-install-configure-dns-server) (RU) | Docs | Free |
| [Microsoft Learn RU: Group Policy Management Console](https://learn.microsoft.com/ru-ru/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) (RU) | Docs | Free |
| [Microsoft Learn RU: Group Policy overview](https://learn.microsoft.com/ru-ru/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview) (RU) | Docs | Free |
| [Microsoft Learn RU: IIS documentation](https://learn.microsoft.com/ru-ru/iis/) (RU) | Docs | Free |
| [Microsoft Learn RU: Remote Desktop Services](https://learn.microsoft.com/ru-ru/windows-server/remote/remote-desktop-services/) (RU) | Docs | Free |
| [Microsoft Learn RU: Windows deployment scenarios and tools](https://learn.microsoft.com/ru-ru/windows/deployment/windows-deployment-scenarios-and-tools) (RU) | Docs | Free |
| [Microsoft Learn: AD Certificate Services](https://learn.microsoft.com/en-us/windows-server/identity/ad-cs/active-directory-certificate-services-overview) | Docs | Free |
| [Microsoft Learn: AD DS](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/active-directory-domain-services) | Docs | Free |
| [Microsoft Learn: DHCP](https://learn.microsoft.com/en-us/windows-server/networking/technologies/dhcp/dhcp-top) | Docs | Free |
| [Microsoft Learn: DNS](https://learn.microsoft.com/en-us/windows-server/networking/dns/dns-top) | Docs | Free |
| [Microsoft Learn: File Server Resource Manager](https://learn.microsoft.com/en-us/windows-server/storage/fsrm/fsrm-overview) | Docs | Free |
| [Microsoft Learn: FSMO roles](https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/fsmo-roles) | Docs | Free |
| [Microsoft Learn: Group Policy articles](https://learn.microsoft.com/en-us/search/?terms=group%20policy%20windows%20server) | Docs | Free |
| [Microsoft Learn: IIS](https://learn.microsoft.com/en-us/iis/) | Docs | Free |
| [Microsoft Learn: Remote Access and VPN](https://learn.microsoft.com/en-us/windows-server/remote/remote-access/remote-access) | Docs | Free |
| [Microsoft Learn: Remote Desktop Services](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/welcome-to-rds) | Docs | Free |
| [Microsoft Learn: Windows deployment](https://learn.microsoft.com/en-us/windows/deployment/) | Docs | Free |
| [Microsoft Learn: Windows Deployment Services](https://learn.microsoft.com/en-us/search/?terms=windows%20deployment%20services) | Docs | Free |
| [Microsoft Learn: Windows LAPS](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview) | Docs | Free |
| [Microsoft Learn: Windows Server docs](https://learn.microsoft.com/en-us/windows-server/) | Docs | Free |
| [Microsoft Learn: WSUS](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/get-started/windows-server-update-services-wsus) | Docs | Free |
| [PKI Solutions: AD CS deep dives](https://www.pkisolutions.com) | Docs | Free |
| [PowerShell 101 (Microsoft)](https://learn.microsoft.com/en-us/powershell/scripting/learn/ps101/00-introduction) | Docs | Free |
| [AutomatedLab: build labs with PowerShell](https://github.com/AutomatedLab/AutomatedLab) | Lab | Free |
| [Windows Server 2025 evaluation (180 days)](https://www.microsoft.com/en-us/evalcenter/evaluate-windows-server-2025) | Lab | Free |
| [ITSkillsUP: AD DS, DHCP, domain join and GPO in one lesson](https://www.youtube.com/watch?v=ABPKJ_U5Us8) (RU) | Video | Free |
| [ITSkillsUP: Windows Server, AD, DHCP and GPO playlist](https://youtube.com/playlist?list=PLy5XrqLTpeStTlP_Xf1guWVHSsZvWAQBG) (RU) | Video | Free |
| [Josh Madakor: Active Directory home lab](https://www.youtube.com/@JoshMadakor) | Video | Free |
| [Microsoft: step-by-step Active Directory setup](https://www.youtube.com/watch?v=h3sxduUt5a8) | Video | Free |
| [Windows Server 2019: AD, DNS and DHCP install (older)](https://www.youtube.com/watch?v=eJlMJdlppVE) (RU) | Video | Free |
| [Windows Server 2022 administration course (full video)](https://www.youtube.com/watch?v=ubDXqG7UXrA) | Video | Free |
| [Windows Server 2025 lab: AD, DNS, DHCP, GPO and NAT](https://www.youtube.com/watch?v=O6PttadNdoU) (RU) | Video | Free |
| [WSUS, WDS, RDS, IIS на русском: YouTube search](https://www.youtube.com/results?search_query=Windows+Server+WSUS+WDS+RDS+IIS+настройка+на+русском) (RU) | Video | Free |
| [MSFT WebCast](https://www.youtube.com/@MSFTWebCast) — Step-by-step Windows Server, AD DS, DNS, DHCP and GPO labs. Check the server version before following a video. | Video | Free |

## Exchange and Microsoft 365

| Resource | Type | Cost |
|---|---|---|
| [Udemy: Exchange Server and Exchange Online, hands-on](https://www.udemy.com/course/exchange-server-exchange-online-course-with-hands-on-demos/) | Course | Paid |
| [Exchange Deployment Assistant](https://learn.microsoft.com/en-us/exchange/exchange-deployment-assistant) | Docs | Free |
| [Exchange Team blog: SE is available](https://techcommunity.microsoft.com/blog/Exchange/Exchange-server-subscription-edition-se-is-now-available/4424924) | Docs | Free |
| [Microsoft 365 docs](https://learn.microsoft.com/en-us/microsoft-365/) | Docs | Free |
| [Microsoft Learn RU: Configure mail flow and client access](https://learn.microsoft.com/ru-ru/exchange/plan-and-deploy/post-installation-tasks/configure-mail-flow-and-client-access) (RU) | Docs | Free |
| [Microsoft Learn RU: Exchange Deployment Assistant](https://learn.microsoft.com/ru-ru/exchange/exchange-deployment-assistant) (RU) | Docs | Free |
| [Microsoft Learn RU: Exchange Server documentation](https://learn.microsoft.com/ru-ru/exchange/exchange-server) (RU) | Docs | Free |
| [Microsoft Learn: Exchange hybrid](https://learn.microsoft.com/en-us/search/?terms=exchange%20hybrid%20deployment) | Docs | Free |
| [Microsoft Learn: Exchange Server](https://learn.microsoft.com/exchange/exchange-server) | Docs | Free |
| [Microsoft: Exchange 2016 and 2019 end of support](https://learn.microsoft.com/en-us/troubleshoot/exchange/administration/exchange-2019-2016-end-of-support) | Docs | Free |
| [What's new in Exchange Server SE](https://learn.microsoft.com/en-us/exchange/new-features) | Docs | Free |
| [Microsoft CSS-Exchange scripts (HealthChecker)](https://github.com/microsoft/CSS-Exchange) | Lab | Free |
| [Microsoft Remote Connectivity Analyzer](https://testconnectivity.microsoft.com) | Lab | Free |
| [MxToolbox: MX, SPF, DKIM and DMARC checks](https://mxtoolbox.com) | Lab | Free |
| [Exchange Server 2019 install walkthrough (legacy, isolated lab only)](https://www.youtube.com/watch?v=sXa3TEDDs3I) (RU) | Video | Free |
| [Jonathan Edwards: Microsoft 365](https://www.youtube.com/channel/UCsv09iEutfmPwHGm40og7dg) — Microsoft 365 administration, security and day-to-day operations; useful for the Microsoft 365 integration lesson. | Video | Free |

## Veeam

| Resource | Type | Cost |
|---|---|---|
| [Veeam certification (VMCE+)](https://www.veeam.com/vmce-training.html) | Cert | Paid |
| [MUK Training: Veeam course outline](https://muk.training/ru/courses/veeam-backup-replication-v12-3-configure-manage-and-recover/) (RU) | Course | Paid |
| [Veeam University (free tier)](https://www.veeam.com/support/training/veeam-university.html) | Course | Free tier |
| [Veeam Help Center](https://helpcenter.veeam.com) | Docs | Free |
| [Veeam Backup and Replication Community Edition](https://www.veeam.com/virtual-machine-backup-solution-free.html) | Lab | Free |
| [Veeam B&R 11 community video series and notes](https://forums.veeam.com/viewtopic.php?f=2&t=75963) (RU) | Video | Free |
| [Veeam Backup and Replication walkthrough (older release)](https://www.youtube.com/watch?v=282v5LqIG1A) (RU) | Video | Free |
| [Veeam how-to videos](https://www.veeam.com/how-to-videos.html) | Video | Free |
| [Veeam: Backup and Replication core concepts](https://www.youtube.com/watch?v=i89OJaOALGw) | Video | Free |
| [Veeam: official video channel](https://www.youtube.com/@veeam) — Vendor demos and talks on backup, immutable storage and recovery. Use the roadmap's docs for version-specific procedures. | Video | Free |

## Configuration Manager

| Resource | Type | Cost |
|---|---|---|
| [Microsoft credentials (endpoint administrator and more)](https://learn.microsoft.com/en-us/credentials/) | Cert | Exam fee |
| [Udemy: Mastering SCCM](https://www.udemy.com/course/mastering-sccm/) | Course | Paid |
| [Microsoft Learn RU: Configuration Manager documentation](https://learn.microsoft.com/ru-ru/intune/configmgr/) (RU) | Docs | Free |
| [Microsoft Learn: Configuration Manager](https://learn.microsoft.com/en-us/mem/configmgr/) | Docs | Free |
| [Microsoft Learn: Introduction to Configuration Manager](https://learn.microsoft.com/en-us/mem/configmgr/core/understand/introduction) | Docs | Free |
| [Microsoft Learn: Intune](https://learn.microsoft.com/en-us/mem/intune/) | Docs | Free |
| [Microsoft Learn: Microsoft Deployment Toolkit](https://learn.microsoft.com/en-us/search/?terms=microsoft%20deployment%20toolkit) | Docs | Free |
| [Microsoft: build a Configuration Manager lab](https://learn.microsoft.com/en-us/mem/configmgr/core/get-started/evaluate-with-lab-environment) | Docs | Free |
| [Prajwal Desai: SCCM guides](https://www.prajwaldesai.com) | Docs | Free |
| [Recast: You need a homelab](https://www.recastsoftware.com/resources/you-need-a-homelab/) | Docs | Free |
| [System Center Dudes](https://www.systemcenterdudes.com) | Docs | Free |
| [windows-noob.com: step-by-step guides](https://www.windows-noob.com) | Docs | Free |
| [Microsoft Evaluation Center RU: Configuration Manager](https://www.microsoft.com/ru-ru/evalcenter/evaluate-microsoft-endpoint-configuration-manager) (RU) | Lab | Free |
| [SQL Server downloads (Developer edition)](https://www.microsoft.com/en-us/sql-server/sql-server-downloads) | Lab | Free |
| [SCCM / Configuration Manager на русском: YouTube search](https://www.youtube.com/results?search_query=Microsoft+Configuration+Manager+SCCM+на+русском) (RU) | Video | Free |
| [Intune Training](https://www.youtube.com/@IntuneTraining) — Endpoint enrollment, Autopilot, compliance, configuration profiles and app deployment. Compare older demos with current Microsoft Learn docs. | Video | Free |

## VMware

| Resource | Type | Cost |
|---|---|---|
| [Broadcom VMware education and VCP](https://www.broadcom.com/support/education/vmware) | Cert | Paid |
| [MUK Training: vSphere 8 Install, Configure, Manage](https://muk.training/ru/courses/vmware-vsphere-instalyatsiya-nalashtuvannya-ta-keruvannya-v8/) (RU) | Course | Paid |
| [Udemy: vSphere 8 courses](https://www.udemy.com/courses/search/?q=vsphere%208) | Course | Paid |
| [Broadcom KB: free ESXi 8.0 Update 3e](https://knowledge.broadcom.com/external/article/399823) | Docs | Free |
| [Broadcom TechDocs: vSphere](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere.html) | Docs | Free |
| [VirtualizationHowto: blog and videos](https://www.virtualizationhowto.com) | Docs | Free |
| [vSphere 8 install from scratch (article)](https://www.brotherhoodofforsaken.network/ru/2023/02/22/инсталляция-vsphere-8-0-с-нуля/) (RU) | Docs | Free |
| [William Lam: nested ESXi and homelab](https://williamlam.com) | Docs | Free |
| [Proxmox VE: free hypervisor alternative](https://www.proxmox.com) | Lab | Free |
| [TrueNAS: free iSCSI and NFS storage](https://www.truenas.com) | Lab | Free |
| [VMware Hands-on Labs in the browser](https://labs.hol.vmware.com) | Lab | Free |
| [VMware ESXi 8.0 install and basic setup](https://www.youtube.com/watch?v=3gTnV90tP1w) (RU) | Video | Free |
| [Lawrence Systems](https://www.youtube.com/@LAWRENCESYSTEMS) — Homelab virtualization, networking, NAS, TrueNAS and ZFS. Useful for comparing storage and hypervisor concepts. | Video | Free |
| [VMware: official video channel](https://www.youtube.com/channel/UCZTvfJMhQ5Oc5TFw465tcJQ) — Vendor presentations and VMware platform demos. Cross-check the vSphere version and practise with the existing Hands-on Labs. | Video | Free |

## Security labs: TryHackMe and Hack The Box

| Resource | Type | Cost |
|---|---|---|
| [GOAD: Game of Active Directory lab](https://github.com/Orange-Cyberdefense/GOAD) | Lab | Free |
| [HTB Academy: Introduction to Active Directory](https://academy.hackthebox.com/course/preview/introduction-to-active-directory) | Lab | Free tier |
| [HTB Academy: Introduction to Networking](https://academy.hackthebox.com/course/preview/introduction-to-networking) | Lab | Free tier |
| [HTB Academy: Windows Attacks and Defense](https://academy.hackthebox.com/course/preview/windows-attacks--defense) | Lab | Paid |
| [HTB Academy: Windows Fundamentals](https://academy.hackthebox.com/course/preview/windows-fundamentals) | Lab | Free tier |
| [PingCastle: AD health and risk report](https://www.pingcastle.com) | Lab | Free basic |
| [TryHackMe: Hacking Active Directory](https://tryhackme.com/module/hacking-active-directory) | Lab | Subscription |
| [TryHackMe: Pre Security path](https://tryhackme.com/path/outline/presecurity) | Lab | Free tier |
| [TryHackMe: Windows and AD Fundamentals](https://tryhackme.com/module/windows-and-active-directory-fundamentals) | Lab | Free tier |

## ITIL service management

| Resource | Type | Cost |
|---|---|---|
| [PeopleCert: ITIL 4 Foundation](https://www.peoplecert.org/browse-certifications/it-governance-and-service-management/ITIL-1/itil-4-foundation-2565) | Cert | Exam fee |
| [PeopleCert: ITIL Foundation (Version 5)](https://www.peoplecert.org/browse-certifications/it-governance-and-service-management/ITIL-1/itil-5-foundation-version-50-4154) | Cert | Exam fee |
| [Udemy: ITIL Version 5 Foundation course](https://www.udemy.com/course/itil-5-foundation/) | Course | Paid |
| [ITIL Version 5 Foundation syllabus (PDF)](https://frci.net/media/aroouguh/itil5.pdf) | Docs | Free |
| [PeopleCert: ITIL FAQ](https://www.peoplecert.org/help-and-support/faq-itil) | Docs | Free |
| [Cleverics: What is ITSM?](https://www.youtube.com/watch?v=zv6HACNxyoM) (RU) | Video | Free |
| [ITIL 4 Foundation на русском: YouTube search (concepts only)](https://www.youtube.com/results?search_query=ITIL+4+Foundation+на+русском) (RU) | Video | Free |
| [ITIL Version 5: full YouTube playlist](https://www.youtube.com/playlist?list=PLkhApDOI0gJqQbpx6zezWUdryCKbvsQHJ) | Video | Free |
| [Value Insights: free ITIL Version 5 Foundation course](https://www.youtube.com/watch?v=vbCxB-uBj5E) | Video | Free |
| [ITIL: official channel](https://www.youtube.com/@ITIL-Official) — Optional ITSM talks and practical examples; use the official syllabus for your exam version rather than relying on older videos. | Video | Free |

## General

| Resource | Type | Cost |
|---|---|---|
| [Microsoft Learn: training paths](https://learn.microsoft.com/en-us/training/) | Course | Free |

## IT support

| Resource | Type | Cost |
|---|---|---|
| [Kevtech IT Support](https://www.youtube.com/channel/UClMprMgb8WqWEl6Qo_y04Eg) — Optional refresher: help desk tickets, Windows clients, Active Directory and troubleshooting labs. | Video | Free |

## Linux administration

| Resource | Type | Cost |
|---|---|---|
| [Learn Linux TV](https://www.youtube.com/@LearnLinuxTV) — Keep RHCSA skills active with Linux administration, Bash scripting, SSH, systemd and homelabs. | Video | Free |

## Identity and access

| Resource | Type | Cost |
|---|---|---|
| [Andy Malone MVP: identity and access](https://www.youtube.com/channel/UCGsIaIdB3eLErFObXcQRUqA) — Microsoft Entra ID, MFA, Conditional Access and hybrid identity; study after CCNA and the AD foundation. | Video | Free |

## Next: cloud infrastructure

| Resource | Type | Cost |
|---|---|---|
| [John Savill's Technical Training](https://www.youtube.com/@NTFAQGuy) — Azure architecture, networking and identity; study after CCNA. | Video | Free |
| [AWS Events](https://www.youtube.com/@AWSEventsChannel) — Later track: AWS architecture, networking, IAM and operational case studies from event sessions. Pair with hands-on labs. | Video | Free |

## Automation and scripting

| Resource | Type | Cost |
|---|---|---|
| [PowerShell.org](https://youtube.com/PowerShellOrg) — PowerShell community talks on scripting, remoting, tooling and automation; practise by automating your lab. | Video | Free |
| [freeCodeCamp.org: Python and automation](https://www.youtube.com/@freecodecamp) — Later track: learn Python fundamentals, then write small scripts for parsing logs, inventory and API calls. | Video | Free |
| [HashiCorp: infrastructure as code](https://www.youtube.com/@HashiCorp) — Later track: Terraform provisioning, state, modules and Vault. Pair tutorials with a small test environment. | Video | Free |
| [Red Hat Ansible](https://www.youtube.com/channel/UC8vK473r92EKkppw7k4NKWQ) — Later track: inventories, playbooks, roles and repeatable Linux configuration; a natural next step after RHCSA. | Video | Free |
| [Pro Git: free official book](https://git-scm.com/book) — Reference for commits, branches, remotes and merges. Use Git to document your infrastructure labs. | Docs | Free |

## Next: DevOps and Kubernetes

| Resource | Type | Cost |
|---|---|---|
| [TechWorld with Nana](https://www.youtube.com/channel/UCdngmbVKX1Tgre699-XLlUA) — Later track: Git, CI/CD, Docker, Kubernetes and DevOps concepts; practise one tool at a time. | Video | Free |
| [CNCF: Cloud Native Computing Foundation](https://www.youtube.com/@cncf) — Later track: Kubernetes, cloud-native architecture and production engineering talks. Start with basics before conference deep dives. | Video | Free |

## Next: monitoring and observability

| Resource | Type | Cost |
|---|---|---|
| [Grafana Labs](https://www.youtube.com/channel/UCYCwgQAMm9sTJv0rgwQLCxw) — Later track: Grafana dashboards, Prometheus metrics, Loki logs and alerting. Monitor your own lab as a first project. | Video | Free |

## Next: cyber defense

| Resource | Type | Cost |
|---|---|---|
| [Black Hills Information Security](https://www.youtube.com/@BlackHillsInformationSecurity) — Later specialization: defensive security, incident response, detection and practical workshops in authorized labs. | Video | Free |

## Optional: AI and agentic systems

| Resource | Type | Cost |
|---|---|---|
| [IBM Technology: AI and agentic systems](https://www.youtube.com/@IBMTechnology) — Later reference: AI agents, RAG, cloud architecture, security and automation explainers. Not a prerequisite for CCNA. | Video | Free |
