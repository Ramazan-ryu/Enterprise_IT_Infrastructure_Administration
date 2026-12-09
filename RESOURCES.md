# Study materials

All 142 resources from the [study hub](https://claude.ai/artifact/3wfYL8vJC8VCX1i8UqGuts), grouped by area. **(RU)** marks Russian-language material. Each module folder's README lists the materials for each lesson.

Budget rule: use the free material first, then buy at most one course under $25. Check the provider's page for the current price before paying.

## Check these first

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

- [Networking](#networking)
- [Windows Server and Active Directory](#windows-server-and-active-directory)
- [Exchange and Microsoft 365](#exchange-and-microsoft-365)
- [Veeam](#veeam)
- [Configuration Manager](#configuration-manager)
- [VMware](#vmware)
- [Security labs: TryHackMe and Hack The Box](#security-labs-tryhackme-and-hack-the-box)
- [ITIL service management](#itil-service-management)
- [General](#general)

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
| [John Savill's Technical Training](https://www.youtube.com/@NTFAQGuy) | Video | Free |
| [Josh Madakor: Active Directory home lab](https://www.youtube.com/@JoshMadakor) | Video | Free |
| [Microsoft: step-by-step Active Directory setup](https://www.youtube.com/watch?v=h3sxduUt5a8) | Video | Free |
| [Windows Server 2019: AD, DNS and DHCP install (older)](https://www.youtube.com/watch?v=eJlMJdlppVE) (RU) | Video | Free |
| [Windows Server 2022 administration course (full video)](https://www.youtube.com/watch?v=ubDXqG7UXrA) | Video | Free |
| [Windows Server 2025 lab: AD, DNS, DHCP, GPO and NAT](https://www.youtube.com/watch?v=O6PttadNdoU) (RU) | Video | Free |
| [WSUS, WDS, RDS, IIS на русском: YouTube search](https://www.youtube.com/results?search_query=Windows+Server+WSUS+WDS+RDS+IIS+настройка+на+русском) (RU) | Video | Free |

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

## General

| Resource | Type | Cost |
|---|---|---|
| [Microsoft Learn: training paths](https://learn.microsoft.com/en-us/training/) | Course | Free |
