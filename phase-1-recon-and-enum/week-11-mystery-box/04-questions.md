# Week 11 · Mystery box: Questions (all of Phase 1)

Do these after the hunt. Some answers mention the flags. Answer from memory first, then open each level.

## Basic

<details><summary>1. A default nmap scan shows one open port. Can you say the target has one open port?</summary>

No. By default nmap checks the 1000 most common TCP ports. Use `-p-` for all 65535, and `-sU` for UDP.
</details>

<details><summary>2. What is a banner?</summary>

Text that a service sends as soon as you connect, often with its name and version.
</details>

<details><summary>3. Does robots.txt protect a folder?</summary>

No. It is a polite request to search engines, and everybody can read it. It often points straight at what the owner wanted to hide.
</details>

## Mid

<details><summary>4. Why is scanning UDP slower and less certain than scanning TCP?</summary>

UDP has no handshake. An open port may stay silent, which looks the same as a dropped packet, so nmap says `open|filtered`. A closed port answers with an ICMP (Internet Control Message Protocol) message, and many systems send only a few of those each second.
</details>

<details><summary>5. nmap calls a port "unknown". Give three ways to identify it.</summary>

Connect with `nc` and wait for a banner. Send a normal HTTP request with `curl`. Try another protocol that fits the port or the story. Also read the raw reply that nmap prints when it does not recognise a service.
</details>

<details><summary>6. Why can SNMP with the name "public" be serious, when it is read-only?</summary>

It can give away the device model, firmware, interfaces, routes and neighbours. That is a free map of the network. In versions 1 and 2c the name also travels in clear text.
</details>

## Advanced

<details><summary>7. The diff was clean, but one finding was not fixed. Explain why to a manager.</summary>

"Our tool compares the places it knows how to look at. This file was not one of them. So for every finding we repeat the original steps by hand. Four are fixed. The fifth is hidden better, but still open."
</details>

<details><summary>8. Two of five flags leave no trace in the web log. What would a defender need to see them?</summary>

Something that watches the network, not one application: flow records (NetFlow or IPFIX), a firewall log, or a network sensor such as Zeek or Suricata. An SNMP agent can also log requests with a wrong community name.
</details>

<details><summary>9. Put the five findings in order of seriousness. Defend your order.</summary>

One good answer: SNMP first (it describes the whole device, and the same mistake is often on many devices), then the old settings file (it names an admin user), the internal page, the banner, and the debug header. Another order is fine if you argue from **damage** and **how easy it is**, not from how hard it was to find.
</details>

<details><summary>10. You have only one hour with an unknown target. What is your plan?</summary>

A possible plan: 5 minutes for all TCP ports and the top UDP ports, 10 to identify each service, 25 to go deep on the most unusual one, 10 for content discovery on each website in the background, and 10 to write. Writing time is not optional: a finding without evidence does not count.
</details>

> Score yourself: Basic = ready for Phase 2. Mid = you understand the protocols. Advanced = you can talk to a client.
