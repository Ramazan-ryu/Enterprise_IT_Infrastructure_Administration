# Lab: Can my PC run the course lab?
Module: Before day one · Pre-work · Date:

## Goal
Know whether my computer can run two Windows Server VMs at the same time, and what to buy or rent if it can't.

## Topology
Fill in for the PC I'll use:

| Check | Value | How to find it |
|---|---|---|
| CPU and architecture |  | Windows: `Get-CimInstance Win32_Processor` · macOS: `uname -m` |
| RAM |  | Windows: `(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory/1GB` |
| Free SSD space |  | Windows: `Get-Volume` |
| Virtualization enabled |  | Windows: `systeminfo` → Hyper-V Requirements |
| Hypervisor |  | Hyper-V, VMware Workstation or Proxmox |

Known so far: my MacBook is Apple Silicon (arm64) with 16 GB RAM. It can't run Windows Server x64 or nested ESXi, so I need an x86 PC (32 GB minimum, 64 GB comfortable) or cloud and Hands-on Labs.

## Steps
1. Fill in the table.
2. Plan the VMs: DC01 (2 GB), SRV01 (2 GB), CL01 (4 GB), plus host overhead.
3. Draw the network diagram: one internal switch, 10.10.10.0/24, DC01 .10, SRV01 .20, CL01 by DHCP.

## Proof
Screenshot of two VMs running at the same time, with Task Manager showing memory use.

## What I broke and how I fixed it

## Interview answer
How did I size my lab, and what would I change with more hardware?
