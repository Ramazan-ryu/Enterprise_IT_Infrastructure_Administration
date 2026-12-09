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
