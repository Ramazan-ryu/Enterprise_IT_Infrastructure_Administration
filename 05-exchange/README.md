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
