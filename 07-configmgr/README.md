# Configuration Manager (SCCM)

Course weeks 15–16. Manage hundreds of endpoints from one console: apps, updates and inventory.

One note per lab in this folder, named like `01-short-name.md`. Copy [the template](../TEMPLATE.md) to start.

| # | Lesson | Lab task | Note |
|---|---|---|---|
| 1 | Overview of Configuration Manager | Draw a site design for a 2,000-device company with a head office and three branches, then compare it with what Intune alone would do. | |
| 2 | Installing SCCM prerequisites | Follow Microsoft's lab guide: extend the schema, create System Management with permissions, install SQL Server with SQL_Latin1_General_CP1_CI_AS, then WSUS and the ADK on CM01 (16 GB RAM). | |
| 3 | Microsoft Deployment Toolkit (MDT) | Build a deployment share and capture a reference Windows image. Check Microsoft's current support status for MDT before relying on it at work. | |
| 4 | SCCM installation and initial configuration | Install a standalone primary site, then read ConfigMgrSetup.log and sitecomp.log in CMTrace and explain what they show. | |
| 5 | Client discovery and agent deployment | Enable discovery, create a boundary group for 10.10.10.0/24, push the client to CL01 and CL02, and troubleshoot with ccmsetup.log. | |
| 6 | Application deployment | Deploy 7-Zip (MSI) as required and Notepad++ (EXE) as available in Software Center, then supersede 7-Zip with a newer version. | |
| 7 | Deploying updates to endpoints | Create an automatic deployment rule for Patch Tuesday that reaches Pilot first and Production a week later, inside a maintenance window. | |
| 8 | Reporting and inventory | Install the reporting point, run a low-free-disk-space report and use CMPivot to find every device missing a given update. | |
| 9 | Advanced settings and customisation | Create a WQL collection of all Windows 11 laptops with its own client settings. Stretch goal: deploy Windows with a task sequence. | |
