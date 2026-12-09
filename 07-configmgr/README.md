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

## Materials

**(RU)** marks Russian-language material. The full list is in [RESOURCES.md](../RESOURCES.md).

### 1. Overview of Configuration Manager

- [Microsoft Learn: Configuration Manager](https://learn.microsoft.com/en-us/mem/configmgr/)
- [Prajwal Desai: SCCM guides](https://www.prajwaldesai.com)
- [Microsoft Learn: Intune](https://learn.microsoft.com/en-us/mem/intune/)
- [Microsoft Learn: Introduction to Configuration Manager](https://learn.microsoft.com/en-us/mem/configmgr/core/understand/introduction)
- [Microsoft Learn RU: Configuration Manager documentation](https://learn.microsoft.com/ru-ru/intune/configmgr/) (RU)

### 2. Installing SCCM prerequisites

- [Microsoft: build a Configuration Manager lab](https://learn.microsoft.com/en-us/mem/configmgr/core/get-started/evaluate-with-lab-environment)
- [SQL Server downloads (Developer edition)](https://www.microsoft.com/en-us/sql-server/sql-server-downloads)
- [Recast: You need a homelab](https://www.recastsoftware.com/resources/you-need-a-homelab/)
- [windows-noob.com: step-by-step guides](https://www.windows-noob.com)
- [Microsoft Evaluation Center RU: Configuration Manager](https://www.microsoft.com/ru-ru/evalcenter/evaluate-microsoft-endpoint-configuration-manager) (RU)

### 3. Microsoft Deployment Toolkit (MDT)

- [Microsoft Learn: Microsoft Deployment Toolkit](https://learn.microsoft.com/en-us/search/?terms=microsoft%20deployment%20toolkit)
- [Microsoft Learn: Windows deployment](https://learn.microsoft.com/en-us/windows/deployment/)

### 4. SCCM installation and initial configuration

- [Microsoft: build a Configuration Manager lab](https://learn.microsoft.com/en-us/mem/configmgr/core/get-started/evaluate-with-lab-environment)
- [Prajwal Desai: SCCM guides](https://www.prajwaldesai.com)
- [Udemy: Mastering SCCM](https://www.udemy.com/course/mastering-sccm/)
- [SCCM / Configuration Manager на русском: YouTube search](https://www.youtube.com/results?search_query=Microsoft+Configuration+Manager+SCCM+на+русском) (RU)

### 5. Client discovery and agent deployment

- [Microsoft Learn: Configuration Manager](https://learn.microsoft.com/en-us/mem/configmgr/)
- [Prajwal Desai: SCCM guides](https://www.prajwaldesai.com)
- [System Center Dudes](https://www.systemcenterdudes.com)

### 6. Application deployment

- [Microsoft Learn: Configuration Manager](https://learn.microsoft.com/en-us/mem/configmgr/)
- [Udemy: Mastering SCCM](https://www.udemy.com/course/mastering-sccm/)
- [System Center Dudes](https://www.systemcenterdudes.com)

### 7. Deploying updates to endpoints

- [Microsoft Learn: Configuration Manager](https://learn.microsoft.com/en-us/mem/configmgr/)
- [System Center Dudes](https://www.systemcenterdudes.com)

### 8. Reporting and inventory

- [Microsoft Learn: Configuration Manager](https://learn.microsoft.com/en-us/mem/configmgr/)
- [Prajwal Desai: SCCM guides](https://www.prajwaldesai.com)

### 9. Advanced settings and customisation

- [Microsoft Learn: Configuration Manager](https://learn.microsoft.com/en-us/mem/configmgr/)
- [windows-noob.com: step-by-step guides](https://www.windows-noob.com)
- [Udemy: Mastering SCCM](https://www.udemy.com/course/mastering-sccm/)
- [Microsoft credentials (endpoint administrator and more)](https://learn.microsoft.com/en-us/credentials/)
