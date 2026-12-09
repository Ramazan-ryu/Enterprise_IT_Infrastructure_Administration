# VMware vSphere

Course weeks 17–20. Build, cluster, protect and patch a vSphere environment without downtime.

One note per lab in this folder, named like `01-short-name.md`. Copy [the template](../TEMPLATE.md) to start.

| # | Lesson | Lab task | Note |
|---|---|---|---|
| 1 | Fundamentals of virtualization | Explain in your repository why a company would move 40 physical servers onto 3 ESXi hosts. Include numbers for power, space and recovery time. | |
| 2 | ESXi installation and initial configuration | Install two nested ESXi hosts in Workstation Pro (4 vCPU and 12 GB each, hardware virtualization exposed) and configure NTP and DNS records for both. | |
| 3 | ESXi network architecture | Create separate port groups for VMs, vMotion and storage, each with its own VMkernel adapter. | |
| 4 | Advanced network configuration | In Packet Tracer configure an 802.1Q trunk with VLANs 10, 20 and 30 on an L3 switch. Mirror the same VLANs as ESXi port groups and test failover by disconnecting an uplink. | |
| 5 | VMware Tools and VM networking | Install VMware Tools, switch a VM to VMXNET3, export it as OVF and import it as a template. | |
| 6 | ESXi storage architecture | Create a VMFS datastore, compare thin and thick disks and watch the real space each uses. | |
| 7 | Advanced storage: SAN, NAS, vSAN | Run TrueNAS as a VM, present one iSCSI LUN and one NFS export to both hosts and mount them as shared datastores. | |
| 8 | SAN and NAS design considerations | Add a second iSCSI path, set Round Robin and prove storage survives an uplink failure. | |
| 9 | Installing and configuring vCenter | Deploy a Tiny VCSA (14 GB RAM, 60-day evaluation), create a datacenter, add both hosts and give a junior account read-only access. | |
| 10 | Virtual machine management | Deploy three VMs from a template with a customisation spec. Take a snapshot, change something, revert, then delete it and watch the consolidation. | |
| 11 | vCenter network configuration | Create a distributed switch and migrate management and VM networks to it without losing connectivity. | |
| 12 | VMware cluster architecture | On paper, size a three-host cluster for N+1: how much RAM can you safely allocate? Then explain HA isolation response in your own words. | |
| 13 | Cluster setup and implementation | Create a cluster from both hosts with shared storage, enable HA and DRS, and add an anti-affinity rule so DC01 and DC02 never run on the same host. | |
| 14 | vMotion and load balancing | Live-migrate a VM while a continuous ping runs, then do a Storage vMotion between datastores and count dropped pings. | |
| 15 | Backup and recovery in VMware | Schedule a VCSA file-based backup to an SMB or SFTP target, and back up an ESXi host's configuration with `vim-cmd hostsvc/firmware/backup_config`. | |
| 16 | Update and patch management | Patch the VCSA first, then remediate the hosts one at a time with Lifecycle Manager in maintenance mode, with no VM downtime. | |
