# Exchange Server and Microsoft 365

Course weeks 9–12. Run mail from DNS record to mailbox, keep it highly available, and connect it to the cloud.

One note per lab in this folder, named like `01-short-name.md`. Copy [the template](../TEMPLATE.md) to start.

| # | Lesson | Lab task | Note |
|---|---|---|---|
| 1 | Email systems and protocols | Look up a real domain's MX, SPF and DMARC records in MxToolbox and explain every part. Later, talk SMTP by hand to your own server after `Test-NetConnection mail.lab.local -Port 25`. | |
| 2 | Exchange Server installation | Use the Deployment Assistant, prepare AD and install Exchange SE on EX01 (12 to 16 GB RAM). Run HealthChecker.ps1 and fix what it reports. | |
| 3 | Exchange admin center (EAC/ECP) | Do every task in this module twice, once in the admin center and once in the shell. Create a role group that can only manage recipients. | |
| 4 | Mailbox management | Mail-enable your 100 AD users with `Enable-Mailbox`, create a Helpdesk shared mailbox and an OWA policy that blocks attachments for interns. | |
| 5 | User configuration | Add the accepted domain lab.az, create an address policy for first.last@lab.az and make each UPN match the primary SMTP address. | |
| 6 | Exchange DNS configuration | Create mail and autodiscover records, set every virtual directory's internal and external URL to mail.lab.local, and test with Outlook's Test E-mail AutoConfiguration (Ctrl + right-click the tray icon). | |
| 7 | Send and receive connectors | Create a send connector through a smart host and trace a message end to end with `Get-MessageTrackingLog`. | |
| 8 | SMTP and SMTP relay | Create a dedicated receive connector that lets only your printer's IP relay outbound mail, then prove another IP is refused. | |
| 9 | SSL and security configuration | Request a SAN certificate from your CA with `New-ExchangeCertificate`, enable it for IIS and SMTP, and confirm OWA opens on CL01 with no certificate warning. | |
| 10 | Outlook Anywhere and remote access | Create an Outlook profile on CL01 with only an email address and password, then explain each Autodiscover step the client took. | |
| 11 | Exchange database overview | Create DB02 on its own disk, move 10 mailboxes with `New-MoveRequest`, and check a database's state with `eseutil /mh`. | |
| 12 | Database Availability Group (DAG) | Install EX02, build a two-node DAG with SRV01 as witness, add copies and switch over with `Move-ActiveMailboxDatabase`. Then shut EX01 down and watch the failover. | |
| 13 | Archives and retention policies | Enable archives for Finance, make a policy that moves mail older than a year to the archive, and run `Start-ManagedFolderAssistant`. | |
| 14 | Mailbox permissions and limits | Give the Helpdesk group Full Access and Send As on the shared mailbox, set 2 GB quotas and test each permission from OWA. | |
| 15 | Public folders and offline address book | Create a public folder mailbox and a Projects folder with permissions, then build a custom OAB and force a download in Outlook. | |
| 16 | Exchange migration | The course migrates 2016 to 2019. Also practise the 2026 path: install a new server, move mailboxes, repoint URLs and remove the old server cleanly. | |
| 17 | Microsoft 365 (Office 365) integration | Start a Microsoft 365 trial tenant, add a custom domain, connect Outlook and import a PST with the import service. | |
| 18 | Exchange hybrid configuration | Sync lab users to your trial tenant, run the Hybrid Configuration Wizard and move one mailbox to the cloud and back. | |

## Materials

**(RU)** marks Russian-language material. The full list is in [RESOURCES.md](../RESOURCES.md).

### 1. Email systems and protocols

- [MxToolbox: MX, SPF, DKIM and DMARC checks](https://mxtoolbox.com)
- [Professor Messer: Network+ training](https://www.professormesser.com)
- [Microsoft Learn RU: Configure mail flow and client access](https://learn.microsoft.com/ru-ru/exchange/plan-and-deploy/post-installation-tasks/configure-mail-flow-and-client-access) (RU)

### 2. Exchange Server installation

- [Exchange Deployment Assistant](https://learn.microsoft.com/en-us/exchange/exchange-deployment-assistant)
- [Microsoft Learn: Exchange Server](https://learn.microsoft.com/exchange/exchange-server)
- [What's new in Exchange Server SE](https://learn.microsoft.com/en-us/exchange/new-features)
- [Microsoft CSS-Exchange scripts (HealthChecker)](https://github.com/microsoft/CSS-Exchange)
- [Udemy: Exchange Server and Exchange Online, hands-on](https://www.udemy.com/course/exchange-server-exchange-online-course-with-hands-on-demos/)
- [Microsoft Learn RU: Exchange Deployment Assistant](https://learn.microsoft.com/ru-ru/exchange/exchange-deployment-assistant) (RU)
- [Microsoft: Exchange 2016 and 2019 end of support](https://learn.microsoft.com/en-us/troubleshoot/exchange/administration/exchange-2019-2016-end-of-support)
- [Exchange Server 2019 install walkthrough (legacy, isolated lab only)](https://www.youtube.com/watch?v=sXa3TEDDs3I) (RU)

### 3. Exchange admin center (EAC/ECP)

- [Microsoft Learn: Exchange Server](https://learn.microsoft.com/exchange/exchange-server)
- [Udemy: Exchange Server and Exchange Online, hands-on](https://www.udemy.com/course/exchange-server-exchange-online-course-with-hands-on-demos/)
- [Microsoft Learn RU: Exchange Server documentation](https://learn.microsoft.com/ru-ru/exchange/exchange-server) (RU)

### 4. Mailbox management

- [Microsoft Learn: Exchange Server](https://learn.microsoft.com/exchange/exchange-server)
- [Udemy: Exchange Server and Exchange Online, hands-on](https://www.udemy.com/course/exchange-server-exchange-online-course-with-hands-on-demos/)
- [Microsoft Learn RU: Exchange Server documentation](https://learn.microsoft.com/ru-ru/exchange/exchange-server) (RU)

### 5. User configuration

- [Microsoft Learn: Exchange Server](https://learn.microsoft.com/exchange/exchange-server)

### 6. Exchange DNS configuration

- [Microsoft Learn: Exchange Server](https://learn.microsoft.com/exchange/exchange-server)
- [Microsoft Remote Connectivity Analyzer](https://testconnectivity.microsoft.com)
- [Microsoft Learn RU: Configure mail flow and client access](https://learn.microsoft.com/ru-ru/exchange/plan-and-deploy/post-installation-tasks/configure-mail-flow-and-client-access) (RU)

### 7. Send and receive connectors

- [Microsoft Learn: Exchange Server](https://learn.microsoft.com/exchange/exchange-server)
- [Udemy: Exchange Server and Exchange Online, hands-on](https://www.udemy.com/course/exchange-server-exchange-online-course-with-hands-on-demos/)
- [Microsoft Learn RU: Configure mail flow and client access](https://learn.microsoft.com/ru-ru/exchange/plan-and-deploy/post-installation-tasks/configure-mail-flow-and-client-access) (RU)

### 8. SMTP and SMTP relay

- [Microsoft Learn: Exchange Server](https://learn.microsoft.com/exchange/exchange-server)
- [MxToolbox: MX, SPF, DKIM and DMARC checks](https://mxtoolbox.com)

### 9. SSL and security configuration

- [Microsoft Learn: Exchange Server](https://learn.microsoft.com/exchange/exchange-server)
- [Microsoft CSS-Exchange scripts (HealthChecker)](https://github.com/microsoft/CSS-Exchange)
- [Microsoft Learn: AD Certificate Services](https://learn.microsoft.com/en-us/windows-server/identity/ad-cs/active-directory-certificate-services-overview)

### 10. Outlook Anywhere and remote access

- [Microsoft Learn: Exchange Server](https://learn.microsoft.com/exchange/exchange-server)
- [Microsoft Remote Connectivity Analyzer](https://testconnectivity.microsoft.com)

### 11. Exchange database overview

- [Microsoft Learn: Exchange Server](https://learn.microsoft.com/exchange/exchange-server)

### 12. Database Availability Group (DAG)

- [Microsoft Learn: Exchange Server](https://learn.microsoft.com/exchange/exchange-server)
- [Udemy: Exchange Server and Exchange Online, hands-on](https://www.udemy.com/course/exchange-server-exchange-online-course-with-hands-on-demos/)

### 13. Archives and retention policies

- [Microsoft Learn: Exchange Server](https://learn.microsoft.com/exchange/exchange-server)

### 14. Mailbox permissions and limits

- [Microsoft Learn: Exchange Server](https://learn.microsoft.com/exchange/exchange-server)

### 15. Public folders and offline address book

- [Microsoft Learn: Exchange Server](https://learn.microsoft.com/exchange/exchange-server)

### 16. Exchange migration

- [What's new in Exchange Server SE](https://learn.microsoft.com/en-us/exchange/new-features)
- [Exchange Deployment Assistant](https://learn.microsoft.com/en-us/exchange/exchange-deployment-assistant)
- [Exchange Team blog: SE is available](https://techcommunity.microsoft.com/blog/Exchange/Exchange-server-subscription-edition-se-is-now-available/4424924)
- [Microsoft: Exchange 2016 and 2019 end of support](https://learn.microsoft.com/en-us/troubleshoot/exchange/administration/exchange-2019-2016-end-of-support)
- [Microsoft Learn RU: Exchange Deployment Assistant](https://learn.microsoft.com/ru-ru/exchange/exchange-deployment-assistant) (RU)

### 17. Microsoft 365 (Office 365) integration

- [Microsoft 365 docs](https://learn.microsoft.com/en-us/microsoft-365/)
- [Udemy: Exchange Server and Exchange Online, hands-on](https://www.udemy.com/course/exchange-server-exchange-online-course-with-hands-on-demos/)

### 18. Exchange hybrid configuration

- [Microsoft Learn: Exchange hybrid](https://learn.microsoft.com/en-us/search/?terms=exchange%20hybrid%20deployment)
- [Microsoft 365 docs](https://learn.microsoft.com/en-us/microsoft-365/)
