# Phase 6: Network and infrastructure, the concepts

Read this first, then practise. Topic list and places to learn: [README.md](README.md). Facts checked on 1 January 2027.

This page explains the ideas and the defence. The attack practice belongs on the platforms in [README.md](README.md#where-to-learn).

---

## Contents

- [Week 49: The lab, and why isolation comes first](#week-49-the-lab-and-why-isolation-comes-first)
- [Week 50: Weak services](#week-50-weak-services)
- [Week 51: Metasploit, as an idea](#week-51-metasploit-as-an-idea)
- [Weeks 52 and 53: Privilege escalation](#weeks-52-and-53-privilege-escalation)
- [Week 54: Inside the local network](#week-54-inside-the-local-network)
- [Week 55: Pivoting and tunnelling](#week-55-pivoting-and-tunnelling)
- [Weeks 56 and 57: Active Directory](#weeks-56-and-57-active-directory)
- [Week 58: Wireless](#week-58-wireless)
- [Week 59: Cloud and containers](#week-59-cloud-and-containers)
- [Week 60: Detection review](#week-60-detection-review)
- [Interview questions](#interview-questions)

---

## Week 49: The lab, and why isolation comes first

A training machine such as Metasploitable is open on purpose. On your home network, it would be an open door for everyone there.

| VM network type | Who can reach it | For weak machines? |
| --- | --- | --- |
| Bridged | The whole home network | **Never** |
| NAT (Network Address Translation) | It reaches the internet | No |
| **Host-only** | Only your computer | **Yes** |

Take a **snapshot** before each sitting. Going back to it is faster than repairing.

## Week 50: Weak services

Most break-ins through services have a boring cause:

1. The service was not needed, but it was running.
2. It had a default or weak password.
3. It was old, and a repair already existed.
4. It listened on every network, when it was needed on one.

| Service | Typical problem | Better |
| --- | --- | --- |
| File sharing (SMB, NFS) | Open to guests, old protocol version | Named users, SMB 3, signing |
| Remote login | Telnet, password-only SSH | SSH with keys, no direct root login |
| Management (SNMP) | Version 2c with `public` | SNMPv3 with encryption, management network only |
| Database | Listens on all addresses | Local only, or from the application server only |

**You did this for real:** Grafana, Prometheus and Chroma in NetMind-AI listened on every address. Now they listen on `127.0.0.1`.

## Week 51: Metasploit, as an idea

Metasploit is a framework that keeps tested attack code in one form, the way an NMS plugin framework gives every device driver the same shape.

| Word | Meaning |
| --- | --- |
| Exploit | Code that uses one weakness |
| Payload | What runs afterwards |
| Auxiliary | Helpers such as scanners |
| Session | The connection that results |

**Why defenders must know it:** if a ready-made module exists, no expert is needed. That moves the repair to the top of the list.

**Detection:** default settings are well known to security tools. Look for a service process that starts a shell, or a server that opens a connection to an unknown address.

## Weeks 52 and 53: Privilege escalation

An attacker often arrives as a weak user. Privilege escalation is the way from there to administrator. It is usually a **configuration mistake**, not a clever trick.

| Cause | Linux | Windows | Repair |
| --- | --- | --- | --- |
| Too many rights | Wide `sudo` rules | Users in the Administrators group | Least privilege, regular review |
| A trusted program can be changed | A root job runs a file that anyone can write | A service runs a program in an open folder | File rights |
| Secrets lying around | Passwords in scripts and history | Passwords in files and the registry | A secret store, and new passwords |
| Missing updates | Old kernel | Old system | Patching |

**Detection:** new administrator accounts, `sudo` use by an unusual user, changes to scheduled jobs and services.

## Week 54: Inside the local network

Older local protocols trust every neighbour. ARP (Address Resolution Protocol) has no proof that an answer is true, and DHCP accepts the first server that replies.

| Trust problem | Switch protection |
| --- | --- |
| False ARP answers | Dynamic ARP Inspection |
| False DHCP server | DHCP snooping |
| Too many or wrong devices | Port security, 802.1X |
| Jumping between VLANs | No automatic trunks, unused native VLAN |

This is your home ground: you wrote the command line for Layer 2 switch cards. Say so in interviews. cyber-forge Week 14 goes deeper.

## Week 55: Pivoting and tunnelling

**Pivoting** means using one captured machine as a router to reach the next network. **Tunnelling** hides one protocol in another that the firewall allows.

**Why it works:** many networks are hard outside and soft inside. Outgoing traffic is often free.

**Defence:** small zones, rules between zones, allow outgoing traffic only where needed, separate management network. **Detection:** a normal server that talks to many inner machines, very long connections, DNS with unusually many or long names.

## Weeks 56 and 57: Active Directory

Most companies manage users and computers with Active Directory. Whoever controls it controls the company.

| Word | Meaning |
| --- | --- |
| Domain controller | The server that checks all logins |
| Kerberos | The login system. It gives tickets, so the password does not travel |
| Service account | An account for a program. Often old, strong rights, weak password |
| Group policy | Settings pushed to all computers |

**Three common problems and repairs**

1. **Service accounts with weak passwords.** Use managed service accounts with long, automatic passwords.
2. **Administrators log in everywhere** and leave traces of their login on weak machines. Use **tiers**: domain administrators use only domain controllers and special workstations.
3. **Nobody knows who has which rights.** Review groups and remove old rights.

**Detection:** one account that asks for very many service tickets, logins at unusual times or from unusual machines, changes in the administrator groups.

This is a real gap in your background, and many job adverts ask for it. Give these weeks extra time.

## Week 58: Wireless

| Standard | Judgement |
| --- | --- |
| WEP, WPA | Broken. Replace |
| WPA2 with a shared password | Acceptable with a long password, because it can be guessed offline |
| WPA3 | Better: it resists offline guessing |
| Enterprise (802.1X) | Best for companies: each person has an own login |

**Defence:** a separate guest network, protected management frames, and a check for unknown access points.

## Week 59: Cloud and containers

| Mistake | Repair |
| --- | --- |
| Storage open to everyone | Block public access for the whole account |
| One identity with all rights | Small roles, short-lived keys |
| Keys in a public repo | Key scan before each push (your `repo_leaks.py`) |
| Container runs as root, or holds the Docker socket | Normal user, no socket, read-only file system |
| Old base image | Scan and rebuild |

**Shared responsibility:** the provider secures the cloud itself. You secure what you put in it and how you set it up.

Publishing a port in Docker without an address opens it on **all** addresses. Write `127.0.0.1:8080:80`, as your lab does.

## Week 60: Detection review

Take one story from start to end and ask at each step: *which log would show it, and did an alert fire?*

| Step | Log |
| --- | --- |
| Scan | Firewall, network sensor |
| Login tries | Login log |
| New process | Process log on the machine |
| Move to the next machine | Login log of the second machine |
| Data leaves | Network volume, DNS |

Build a **timeline** with one clock. Without NTP (Network Time Protocol), logs from different machines cannot be put in order.

## Interview questions

<details><summary>How would you limit the damage when one server is captured?</summary>

Small network zones, no shared administrator passwords, least privilege, filtered outgoing traffic, and alerts for a server that suddenly talks to many others. The aim is that one machine stays one machine.
</details>

<details><summary>Why is a flat network a problem?</summary>

Every machine can reach every other one. So one weak printer or test server gives a path to the important systems.
</details>
