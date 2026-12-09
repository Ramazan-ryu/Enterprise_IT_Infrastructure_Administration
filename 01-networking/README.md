# Networking essentials

Course weeks 1–2. Explain how a packet travels end to end, and run DHCP and DNS like a professional.

One note per lab in this folder, named like `01-short-name.md`. Copy [the template](../TEMPLATE.md) to start.

| # | Lesson | Lab task | Note |
|---|---|---|---|
| 1 | Networking basics, OSI and TCP/IP | Capture a website visit in Wireshark. Find the ARP request, the DNS query, the TCP three-way handshake and the TLS hello, and write which layer each belongs to. | |
| 2 | IP addressing and subnetting | Split 10.10.0.0/16 with VLSM for 500 users, 200 users, 60 servers, 10 printers and 4 point-to-point links. Then configure PAT on OPNsense or a Packet Tracer router and read the translation table. | |
| 3 | Routing fundamentals | In Packet Tracer connect three routers. Route with static routes first, then replace them with OSPF. Break a link and watch it converge. On Windows, read `route print` and `tracert`. | |
| 4 | Network security: firewalls and VPN | Allow RDP only from 10.10.10.0/24 with `New-NetFirewallRule`. Then build a remote-access VPN (IKEv2 or L2TP/IPsec) on RRAS or OPNsense and connect a client. | |
| 5 | DHCP configuration and management | Run DHCP on DC01 and SRV01 as a load-balance failover pair. Add a policy that gives printers their own range, relay to a second subnet, then back up with `Export-DhcpServer` and restore. | |
| 6 | DNS (Domain Name System) | Create forward and reverse zones, a conditional forwarder and a CNAME. Find your domain controllers with `nslookup -type=SRV _ldap._tcp.dc._msdcs.lab.local`. Break a record on purpose and fix it. | |

## Materials

**(RU)** marks Russian-language material. The full list is in [RESOURCES.md](../RESOURCES.md).

### 1. Networking basics, OSI and TCP/IP

- [Jeremy's IT Lab: free CCNA course and Packet Tracer labs](https://www.youtube.com/@JeremysITLab)
- [Professor Messer: Network+ training](https://www.professormesser.com)
- [Wireshark](https://www.wireshark.org)
- [TryHackMe: Pre Security path](https://tryhackme.com/path/outline/presecurity)
- [Jeremy's IT Lab: CCNA 200-301 playlist (v1.1)](https://www.youtube.com/playlist?list=PLxbwE86jKRgMpuZuLBivzlM8s2Dk5lXBQ)
- [Cisco Skills for All: free networking courses](https://skillsforall.com/)
- [CCNA 200-301 на русском: YouTube search](https://www.youtube.com/results?search_query=CCNA+200-301+на+русском) (RU)

### 2. IP addressing and subnetting

- [Practical Networking: subnetting and packet travel](https://www.practicalnetworking.net)
- [SubnettingPractice.com: daily drills](https://subnettingpractice.com)
- [Jeremy's IT Lab: free CCNA course and Packet Tracer labs](https://www.youtube.com/@JeremysITLab)
- [Cisco Packet Tracer](https://www.netacad.com/cisco-packet-tracer)
- [Cisco Networking Academy Azerbaijan: Networking Basics](https://www.netacad.az/en/networking-basics/)
- [CCNA 200-301 на русском: YouTube search](https://www.youtube.com/results?search_query=CCNA+200-301+на+русском) (RU)

### 3. Routing fundamentals

- [Jeremy's IT Lab: free CCNA course and Packet Tracer labs](https://www.youtube.com/@JeremysITLab)
- [Cisco Packet Tracer](https://www.netacad.com/cisco-packet-tracer)
- [HTB Academy: Introduction to Networking](https://academy.hackthebox.com/course/preview/introduction-to-networking)
- [Cisco CCNA exam topics v1.1 (official blueprint)](https://learningnetwork.cisco.com/s/ccna-exam-topics)
- [Jeremy's IT Lab: CCNA 200-301 playlist (v1.1)](https://www.youtube.com/playlist?list=PLxbwE86jKRgMpuZuLBivzlM8s2Dk5lXBQ)

### 4. Network security: firewalls and VPN

- [Microsoft Learn: Remote Access and VPN](https://learn.microsoft.com/en-us/windows-server/remote/remote-access/remote-access)
- [OPNsense: free router and firewall for your lab](https://opnsense.org)
- [Professor Messer: Network+ training](https://www.professormesser.com)
- [TryHackMe: Pre Security path](https://tryhackme.com/path/outline/presecurity)
- [Microsoft Learn path: Windows Server network infrastructure](https://learn.microsoft.com/en-us/training/paths/windows-server-network-infrastructure/)

### 5. DHCP configuration and management

- [Microsoft Learn: DHCP](https://learn.microsoft.com/en-us/windows-server/networking/technologies/dhcp/dhcp-top)
- [John Savill's Technical Training](https://www.youtube.com/@NTFAQGuy)
- [Professor Messer: Network+ training](https://www.professormesser.com)
- [Microsoft Learn path: Windows Server network infrastructure](https://learn.microsoft.com/en-us/training/paths/windows-server-network-infrastructure/)
- [Microsoft Learn RU: DHCP server quickstart](https://learn.microsoft.com/ru-ru/windows-server/networking/technologies/dhcp/quickstart-install-configure-dhcp-server) (RU)
- [ITSkillsUP: Windows Server, AD, DHCP and GPO playlist](https://youtube.com/playlist?list=PLy5XrqLTpeStTlP_Xf1guWVHSsZvWAQBG) (RU)

### 6. DNS (Domain Name System)

- [Microsoft Learn: DNS](https://learn.microsoft.com/en-us/windows-server/networking/dns/dns-top)
- [Professor Messer: Network+ training](https://www.professormesser.com)
- [Jeremy's IT Lab: free CCNA course and Packet Tracer labs](https://www.youtube.com/@JeremysITLab)
- [Microsoft Learn path: Windows Server network infrastructure](https://learn.microsoft.com/en-us/training/paths/windows-server-network-infrastructure/)
- [Microsoft Learn RU: DNS server quickstart](https://learn.microsoft.com/ru-ru/windows-server/networking/dns/quickstart-install-configure-dns-server) (RU)
- [Microsoft Learn RU: DNS and AD DS](https://learn.microsoft.com/ru-ru/windows-server/identity/ad-ds/plan/dns-and-ad-ds) (RU)
