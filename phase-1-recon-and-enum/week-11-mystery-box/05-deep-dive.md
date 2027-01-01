# Week 11 · Mystery box: Deep dive (optional)

_**Spoilers.** Read this after the hunt. It opens up the box and shows how each part works._

## The box in one picture

```
cr-mystery  (one Python program, no extra libraries)
├─ 2121/tcp    file service      speaks first: the banner
├─ 18080/tcp   website           honest 404, robots.txt, /old/, a debug header
├─ 27080/tcp   single-page app   answers 200 to everything
└─ 161/udp     SNMP agent        answers only to the community name "public"
```
Now you may read `labs/mystery/box.py`. It is about 190 lines.

## SNMP, byte by byte
You have worked with SNMP at scale. Here is what is on the wire. A request is a set of boxes inside boxes, and each box is **type, length, value**:

```
30 27                       SEQUENCE, 39 bytes
   02 01 00                 INTEGER 0              version 1
   04 06 70 75 62 6c 69 63  OCTET STRING "public"  community name, in clear text
   a0 1a                    GetRequest
      02 02 6f 0c           INTEGER 28428          request number
      ...
      06 08 2b 06 01 02 01 01 01 00                1.3.6.1.2.1.1.1.0 = sysDescr.0
```
The first two numbers, 1 and 3, are packed into one byte: 1 × 40 + 3 = 43 = `2b`.

**See it live.** In Kali, with the original box running:
```bash
tshark -i any -f "udp port 161" -x -c 2 &
sleep 2; nmap -sU -p161 --script snmp-sysdescr cr-mystery
```
- `-i any` listens on every interface, `-f` is the capture filter, `-x` prints the bytes, `-c 2` stops after two packets.

> ✅ **You should see** `public` in the text column on the right. Everyone on the path can read it. That is the reason for SNMP version 3.

**A true story from building this box.** The first version left out one number in that object identifier: 1.3.6.1.2.1.**1**. The agent answered, nmap said "open", and the script printed nothing. Only the raw bytes showed why. When a tool is silent, look at the wire.

## Why nmap says "unknown" for a plain website
nmap matches replies against a large list of known programs. NorthGate is invented, so nothing matches. nmap then prints a **fingerprint**: the raw reply, escaped. Run `nmap -sV -p18080 cr-mystery` and look for `HTTP` inside it. The answer is there. The tool just did not draw the conclusion.

## How the box protects you
A vulnerable target should not become a real hole.

| Setting in `labs/mystery/docker-compose.yml` | What it stops |
| --- | --- |
| no `ports:` | Nobody outside the lab network can reach it, not even your own browser |
| `user: "65534:65534"` | It runs as "nobody", not as root |
| `read_only: true` | Nobody can store a file in it |
| `cap_drop: [ALL]` | No special kernel rights |
| `no-new-privileges` | A program inside cannot gain more rights |
| `mem_limit`, `pids_limit` | It cannot eat your laptop |

You can use the same six lines for your own services.

## The architect's view
All five flags come from **information given away**, not from a broken program. No patch fixes them. What does:
- a list of every open port, with an owner for each
- a build step that refuses `.bak` files and debug headers
- management protocols on a management network only
- a retest that repeats the evidence

## Where AI fits
Give a model your **finished** findings table and ask: "What would a doubtful client question here?" That improves your report. Do not give it the hunt itself this week. The skill you are training is choosing the next step.

## Go further
- Extend the toolkit: save all response headers in `web_profile`, then report the ones nobody expects.
- Add a UDP stage: `nmap -sU --top-ports 20 -oX -`. `parse_nmap` can nearly read it already. Decide what to do with `open|filtered`.
- Change the box: add a sixth flag, and give it to a friend.
