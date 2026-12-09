# Veeam backup and recovery

Course weeks 13–14. Prove you can bring back any server, mailbox or file after a disaster.

One note per lab in this folder, named like `01-short-name.md`. Copy [the template](../TEMPLATE.md) to start.

| # | Lesson | Lab task | Note |
|---|---|---|---|
| 1 | Veeam architecture | Draw your lab's Veeam architecture, decide where each component runs and why, and commit the diagram to your repository. | |
| 2 | Veeam installation | Install Veeam Backup and Replication Community Edition on VBR01 and run a first backup of DC01. | |
| 3 | Veeam with VMware | Add the nested ESXi host from pre-work to Veeam, back up a VM and find which transport mode the job log used. | |
| 4 | Backup network design | Add a second NIC on a backup network, set it as preferred and prove the traffic uses it with Resource Monitor. | |
| 5 | Storage design and repositories | Create a ReFS repository on Windows and a hardened Ubuntu repository with 7-day immutability. Try to delete an immutable backup and note what happens. | |
| 6 | Creating backup jobs | Back up DC01, EX01 and SRV01 with application-aware processing, daily retention and weekly GFS, then add a SureBackup job. | |
| 7 | Replication and data recovery | Replicate SRV01 to a second host, fail over and fail back. Then Instant-Recover a VM and time how long it takes to boot. | |
| 8 | Active Directory backup | Delete an OU with 20 users, then restore it, group memberships included, with Veeam Explorer for Active Directory. | |
| 9 | Exchange Server backup | Back up EX01, delete a mailbox folder and restore it with Veeam Explorer for Exchange. | |
| 10 | Windows file system recovery | Restore a deleted share folder with its NTFS permissions intact, then protect a standalone machine with Veeam Agent. | |
