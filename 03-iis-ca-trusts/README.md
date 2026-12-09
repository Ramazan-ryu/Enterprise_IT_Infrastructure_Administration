# IIS, certificates and advanced AD

Course weeks 5–6. Publish secure web services with your own PKI and run AD across sites and forests.

One note per lab in this folder, named like `01-short-name.md`. Copy [the template](../TEMPLATE.md) to start.

| # | Lesson | Lab task | Note |
|---|---|---|---|
| 1 | Internet Information Services (IIS) | Host intranet.lab.local and app.lab.local on one IP with host headers, each in its own application pool, and add an HTTP to HTTPS redirect with URL Rewrite. | |
| 2 | Certificate Authority (AD CS) | Install an Enterprise Root CA on CA01, publish a web server template, issue a *.lab.local wildcard and bind it in IIS. Check CRL and AIA with `certutil -verify -urlfetch`. Read about the ESC1 template misconfiguration and make sure yours isn't vulnerable. | |
| 3 | Advanced AD design and replication | Create a Branch site and subnet, promote an RODC there and cache only branch users' passwords. Check health with `repadmin /replsummary` and `dcdiag /v`. | |
| 4 | Trusts and functional levels | Build a second forest, partner.local, add conditional forwarders both ways and create a two-way forest trust with selective authentication. Give one partner group access to a share in lab.local. | |

## Materials

**(RU)** marks Russian-language material. The full list is in [RESOURCES.md](../RESOURCES.md).

### 1. Internet Information Services (IIS)

- [Microsoft Learn: IIS](https://learn.microsoft.com/en-us/iis/)
- [Udemy: Windows Server 2025 Beginners Guide and Labs](https://www.udemy.com/course/windows-server-2025-beginners-guide/)
- [Microsoft Learn path: Administer IIS](https://learn.microsoft.com/en-us/training/paths/administer-internet-information-services/)
- [Microsoft Learn RU: IIS documentation](https://learn.microsoft.com/ru-ru/iis/) (RU)

### 2. Certificate Authority (AD CS)

- [Microsoft Learn: AD Certificate Services](https://learn.microsoft.com/en-us/windows-server/identity/ad-cs/active-directory-certificate-services-overview)
- [PKI Solutions: AD CS deep dives](https://www.pkisolutions.com)
- [John Savill's Technical Training](https://www.youtube.com/@NTFAQGuy)
- [Microsoft Learn module: Implement and manage AD CS](https://learn.microsoft.com/en-us/training/modules/implement-manage-active-directory-certificate-services/)
- [Microsoft Learn RU: AD Certificate Services overview](https://learn.microsoft.com/ru-ru/windows-server/identity/ad-cs/active-directory-certificate-services-overview) (RU)

### 3. Advanced AD design and replication

- [Microsoft Learn: AD DS](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/active-directory-domain-services)
- [John Savill's Technical Training](https://www.youtube.com/@NTFAQGuy)
- [HTB Academy: Introduction to Active Directory](https://academy.hackthebox.com/course/preview/introduction-to-active-directory)
- [Microsoft Learn path: Active Directory Domain Services](https://learn.microsoft.com/en-us/training/paths/active-directory-domain-services/)
- [Windows Server 2022 administration course (full video)](https://www.youtube.com/watch?v=ubDXqG7UXrA)

### 4. Trusts and functional levels

- [Microsoft Learn: AD DS](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/active-directory-domain-services)
- [TryHackMe: Hacking Active Directory](https://tryhackme.com/module/hacking-active-directory)
- [HTB Academy: Windows Attacks and Defense](https://academy.hackthebox.com/course/preview/windows-attacks--defense)
- [Windows Server 2022 administration course (full video)](https://www.youtube.com/watch?v=ubDXqG7UXrA)
