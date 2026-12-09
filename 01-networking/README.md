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
