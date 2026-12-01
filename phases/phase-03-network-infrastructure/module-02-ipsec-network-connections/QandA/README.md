# IPsec Q&A

**Q: Is an IPsec tunnel the same as a private-access connector?**
A: No. Tunnel connectivity is network-oriented; connector access is a separate private resource path.

**Q: Tunnel is established, but an app fails. What next?**
A: Validate routes, return path, firewall, DNS (if hostname), target TCP port, TLS and application response.

**Q: What is redundancy?**
A: A design with alternate paths/peers where supported, validated through controlled failover tests rather than assumed from configuration.
