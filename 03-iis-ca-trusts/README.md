# IIS, certificates and advanced AD

Course weeks 5–6. Publish secure web services with your own PKI and run AD across sites and forests.

One note per lab in this folder, named like `01-short-name.md`. Copy [the template](../TEMPLATE.md) to start.

| # | Lesson | Lab task | Note |
|---|---|---|---|
| 1 | Internet Information Services (IIS) | Host intranet.lab.local and app.lab.local on one IP with host headers, each in its own application pool, and add an HTTP to HTTPS redirect with URL Rewrite. | |
| 2 | Certificate Authority (AD CS) | Install an Enterprise Root CA on CA01, publish a web server template, issue a *.lab.local wildcard and bind it in IIS. Check CRL and AIA with `certutil -verify -urlfetch`. Read about the ESC1 template misconfiguration and make sure yours isn't vulnerable. | |
| 3 | Advanced AD design and replication | Create a Branch site and subnet, promote an RODC there and cache only branch users' passwords. Check health with `repadmin /replsummary` and `dcdiag /v`. | |
| 4 | Trusts and functional levels | Build a second forest, partner.local, add conditional forwarders both ways and create a two-way forest trust with selective authentication. Give one partner group access to a share in lab.local. | |
