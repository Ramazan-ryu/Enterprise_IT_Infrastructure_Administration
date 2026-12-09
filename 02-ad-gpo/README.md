# Active Directory and Group Policy

Course weeks 3–4. Design, build and control a domain the way a real company does.

One note per lab in this folder, named like `01-short-name.md`. Copy [the template](../TEMPLATE.md) to start.

| # | Lesson | Lab task | Note |
|---|---|---|---|
| 1 | Active Directory basics | Promote DC01 for lab.local. Design OUs by department, bulk-create 100 users from a CSV with `New-ADUser`, then build AGDLP groups for a Finance share. | |
| 2 | FSMO roles | Promote DC02. Check holders with `netdom query fsmo`, transfer all roles with `Move-ADDirectoryServerOperationMasterRole`, then power DC02 off for good, seize the roles on DC01 and clean up its metadata. | |
| 3 | Group Policy management | Deploy Windows LAPS to the Workstations OU, redirect Documents to \\\\SRV01\\Redirect$, block USB storage, then troubleshoot a GPO that doesn't apply with `gpresult /h report.html`. | |
