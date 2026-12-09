# Active Directory and Group Policy

Course weeks 3–4. Design, build and control a domain the way a real company does.

One note per lab in this folder, named like `01-short-name.md`. Copy [the template](../TEMPLATE.md) to start.

| # | Lesson | Lab task | Note |
|---|---|---|---|
| 1 | Active Directory basics | Promote DC01 for lab.local. Design OUs by department, bulk-create 100 users from a CSV with `New-ADUser`, then build AGDLP groups for a Finance share. | |
| 2 | FSMO roles | Promote DC02. Check holders with `netdom query fsmo`, transfer all roles with `Move-ADDirectoryServerOperationMasterRole`, then power DC02 off for good, seize the roles on DC01 and clean up its metadata. | |
| 3 | Group Policy management | Deploy Windows LAPS to the Workstations OU, redirect Documents to \\\\SRV01\\Redirect$, block USB storage, then troubleshoot a GPO that doesn't apply with `gpresult /h report.html`. | |

## Materials

**(RU)** marks Russian-language material. The full list is in [RESOURCES.md](../RESOURCES.md).

### 1. Active Directory basics

- [Microsoft Learn: AD DS](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/active-directory-domain-services)
- [Josh Madakor: Active Directory home lab](https://www.youtube.com/@JoshMadakor)
- [Udemy: Active Directory on Windows Server 2025, Hands-On Labs](https://www.udemy.com/course/active-directory-on-windows-server-2025-hands-on-labs/)
- [TryHackMe: Windows and AD Fundamentals](https://tryhackme.com/module/windows-and-active-directory-fundamentals)
- [HTB Academy: Introduction to Active Directory](https://academy.hackthebox.com/course/preview/introduction-to-active-directory)
- [Microsoft Learn path: Active Directory Domain Services](https://learn.microsoft.com/en-us/training/paths/active-directory-domain-services/)
- [Microsoft: step-by-step Active Directory setup](https://www.youtube.com/watch?v=h3sxduUt5a8)
- [Microsoft Learn RU: AD DS deployment](https://learn.microsoft.com/ru-ru/windows-server/identity/ad-ds/deploy/ad-ds-deployment) (RU)
- [ITSkillsUP: Windows Server, AD, DHCP and GPO playlist](https://youtube.com/playlist?list=PLy5XrqLTpeStTlP_Xf1guWVHSsZvWAQBG) (RU)
- [Windows Server 2025 lab: AD, DNS, DHCP, GPO and NAT](https://www.youtube.com/watch?v=O6PttadNdoU) (RU)
- [Udemy (Russian): Windows Server and Active Directory](https://www.udemy.com/course/windows-server-active-directory/) (RU)

### 2. FSMO roles

- [Microsoft Learn: FSMO roles](https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/fsmo-roles)
- [John Savill's Technical Training](https://www.youtube.com/@NTFAQGuy)
- [Microsoft Learn: AD DS](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/active-directory-domain-services)
- [Windows Server 2022 administration course (full video)](https://www.youtube.com/watch?v=ubDXqG7UXrA)
- [Microsoft Learn RU: AD DS deployment](https://learn.microsoft.com/ru-ru/windows-server/identity/ad-ds/deploy/ad-ds-deployment) (RU)

### 3. Group Policy management

- [Microsoft Learn: Group Policy articles](https://learn.microsoft.com/en-us/search/?terms=group%20policy%20windows%20server)
- [Microsoft Learn: Windows LAPS](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview)
- [Udemy: Windows Server 2025 Beginners Guide and Labs](https://www.udemy.com/course/windows-server-2025-beginners-guide/)
- [PingCastle: AD health and risk report](https://www.pingcastle.com)
- [Coursera: Windows Server 2025 Administration Fundamentals](https://www.coursera.org/specializations/packt-windows-server-2025-administration-fundamentals)
- [Microsoft Learn path: Secure Windows Server infrastructure](https://learn.microsoft.com/en-us/training/paths/secure-windows-server-infrastructure/)
- [Microsoft Learn RU: Group Policy overview](https://learn.microsoft.com/ru-ru/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview) (RU)
- [Microsoft Learn RU: Group Policy Management Console](https://learn.microsoft.com/ru-ru/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console) (RU)
- [Microsoft Learn RU: Secure Windows Server infrastructure](https://learn.microsoft.com/ru-ru/training/paths/secure-windows-server-infrastructure/) (RU)
- [ITSkillsUP: AD DS, DHCP, domain join and GPO in one lesson](https://www.youtube.com/watch?v=ABPKJ_U5Us8) (RU)
