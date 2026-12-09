# File services, RDS, WSUS and WDS

Course weeks 7–8. Run the everyday services users depend on: files, remote apps, updates and OS installs.

One note per lab in this folder, named like `01-short-name.md`. Copy [the template](../TEMPLATE.md) to start.

| # | Lesson | Lab task | Note |
|---|---|---|---|
| 1 | File server design and permissions | Create department shares with AGDLP groups and access-based enumeration. Add a 5 GB FSRM quota and a file screen that blocks .exe and .mp3, then verify with the Effective Access tab. | |
| 2 | Remote Desktop Services (RDS) | Do a quick-start RDS deployment, publish Calculator as a RemoteApp, put RD Gateway in front with your wildcard certificate and connect from CL01. | |
| 3 | WSUS installation and configuration | Install WSUS on SRV01 with WID and sync only Windows 11 and Server 2025 security and critical updates. | |
| 4 | WSUS update management | Create Pilot and Production groups. Approve to Pilot, wait, then approve to Production with a deadline. Run the Server Cleanup Wizard. | |
| 5 | WSUS Group Policy configuration | Build a GPO that points clients at WSUS with client-side targeting, then confirm on CL01 with `Get-WindowsUpdateLog` and the WindowsUpdate\\AU registry key. | |
| 6 | Windows Deployment Services (WDS) | Install WDS on SRV01, add boot and install images, and PXE-boot a blank UEFI VM to install Windows. Write down which DHCP settings were needed and why. | |

## Materials

**(RU)** marks Russian-language material. The full list is in [RESOURCES.md](../RESOURCES.md).

### 1. File server design and permissions

- [Microsoft Learn: File Server Resource Manager](https://learn.microsoft.com/en-us/windows-server/storage/fsrm/fsrm-overview)
- [Udemy: Windows Server 2025 Beginners Guide and Labs](https://www.udemy.com/course/windows-server-2025-beginners-guide/)
- [Windows Server 2022 administration course (full video)](https://www.youtube.com/watch?v=ubDXqG7UXrA)
- [Udemy: Windows Server 2022 Administration](https://www.udemy.com/course/windows-server-2022-administration-d/)

### 2. Remote Desktop Services (RDS)

- [Microsoft Learn: Remote Desktop Services](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/welcome-to-rds)
- [John Savill's Technical Training](https://www.youtube.com/@NTFAQGuy)
- [Microsoft Learn RU: Remote Desktop Services](https://learn.microsoft.com/ru-ru/windows-server/remote/remote-desktop-services/) (RU)
- [WSUS, WDS, RDS, IIS на русском: YouTube search](https://www.youtube.com/results?search_query=Windows+Server+WSUS+WDS+RDS+IIS+настройка+на+русском) (RU)

### 3. WSUS installation and configuration

- [Microsoft Learn: WSUS](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/get-started/windows-server-update-services-wsus)
- [Microsoft Learn RU: Deploy WSUS](https://learn.microsoft.com/ru-ru/windows-server/administration/windows-server-update-services/deploy/deploy-windows-server-update-services) (RU)

### 4. WSUS update management

- [Microsoft Learn: WSUS](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/get-started/windows-server-update-services-wsus)
- [Microsoft Learn RU: Deploy WSUS](https://learn.microsoft.com/ru-ru/windows-server/administration/windows-server-update-services/deploy/deploy-windows-server-update-services) (RU)

### 5. WSUS Group Policy configuration

- [Microsoft Learn: WSUS](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/get-started/windows-server-update-services-wsus)
- [Microsoft Learn: Group Policy articles](https://learn.microsoft.com/en-us/search/?terms=group%20policy%20windows%20server)
- [Microsoft Learn RU: Deploy WSUS](https://learn.microsoft.com/ru-ru/windows-server/administration/windows-server-update-services/deploy/deploy-windows-server-update-services) (RU)

### 6. Windows Deployment Services (WDS)

- [Microsoft Learn: Windows Deployment Services](https://learn.microsoft.com/en-us/search/?terms=windows%20deployment%20services)
- [Microsoft Learn: Windows deployment](https://learn.microsoft.com/en-us/windows/deployment/)
- [Microsoft Learn RU: Windows deployment scenarios and tools](https://learn.microsoft.com/ru-ru/windows/deployment/windows-deployment-scenarios-and-tools) (RU)
- [WSUS, WDS, RDS, IIS на русском: YouTube search](https://www.youtube.com/results?search_query=Windows+Server+WSUS+WDS+RDS+IIS+настройка+на+русском) (RU)
