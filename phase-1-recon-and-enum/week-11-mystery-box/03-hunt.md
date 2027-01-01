# Week 11 · Mystery box: Hunt (the exam)

**Target:** `cr-mystery`. **Goal:** five flags like `CR{some_words}`. Work in **Kali**.

## Rules
- Do not open `labs/mystery/box.py` or `test_mystery.py`.
- Write each finding in `my-findings.md` **when you find it**, with the exact command.
- Stuck for 10 minutes? Open **one** hint. Using hints is not failing.

## Check your flags
```bash
python3 labs/mystery/check_flags.py 'CR{first}' 'CR{second}'
```

## Score

| Result | Meaning |
| --- | --- |
| 5 flags, no hints | Excellent. You are ahead of the plan |
| 5 flags, some hints | Passed. This is the normal result |
| 3 or 4 flags | Good. Read the answers, wait two days, then try again |
| 0 to 2 flags | Repeat Weeks 5 and 8, then come back |

## Hints, from small to large

<details><summary>Where do I start?</summary>

With the doors. A default nmap scan checks only the 1000 most common TCP ports.

</details>

<details><summary>My toolkit found two websites. What now?</summary>

The toolkit gives you a map. It does not read the pages for you. Visit every path it lists, by hand. Then look at what it does **not** print.

</details>

<details><summary>One open port is not a website</summary>

Some services speak first. Connect and listen: `nc <target> <port>`. Press `Ctrl+C` to leave.

</details>

<details><summary>Everything in the browser says 200</summary>

Week 8, Juice Shop. The status code tells you nothing here. What else differs between two answers?

</details>

<details><summary>I have four flags and every TCP port is done</summary>

TCP is only half of the doors. Your toolkit's README says what it does not scan. Which service on that list do you know very well from network management?

</details>

## Answers

<details><summary>Flag 1: the service that talks first</summary>

```bash
nmap -p- cr-mystery          # 2121, 18080 and 27080. Only 2121 is in nmap's default list
nc cr-mystery 2121
```
`CR{say_hello_first}` is in the **banner**, the text a service sends before you log in.
**Fix:** close the service if nobody needs it, and never put internal notes in a banner.

</details>

<details><summary>Flag 2: the old file</summary>

```bash
curl -s http://cr-mystery:18080/robots.txt
curl -s http://cr-mystery:18080/old/
curl -s http://cr-mystery:18080/old/site.conf.bak
```
`CR{old_files_talk}`. `robots.txt` asks search engines to stay away from `/old/`, and so tells everybody where to look.
**Fix:** delete the file. Turning off the folder list is not enough.

</details>

<details><summary>Flag 3: in a place the page does not show</summary>

```bash
curl -sI http://cr-mystery:18080/
```
`CR{headers_leak_too}` is in the `X-Debug-Build` header. Your toolkit does not report unknown headers. That is a good idea for your `my_rules.py`, but `recon.py` must save all headers first.
**Fix:** remove debug headers from the live site.

</details>

<details><summary>Flag 4: size, not status</summary>

```bash
curl -s http://cr-mystery:27080/no-such-page | wc -c      # 623
ffuf -u http://cr-mystery:27080/FUZZ -w /opt/seclists/Discovery/Web-Content/common.txt -fs 623
curl -s http://cr-mystery:27080/internal
```
`CR{size_not_status}`. Every unknown path answers 200 with 623 bytes, a **soft 404**. Only `/internal` has another size.
**Fix:** put the page behind a login, and send a real 404 for unknown paths.

</details>

<details><summary>Flag 5: the other half of the doors</summary>

```bash
nmap -sU --top-ports 20 cr-mystery
nmap -sU -p161 --script snmp-sysdescr cr-mystery
```
`CR{public_is_not_private}`. Port 161 is SNMP (Simple Network Management Protocol), and it answers to the default community name `public`.

- `-sU` scans UDP. `--top-ports 20` keeps it short, because UDP scans are slow.
- `snmp-sysdescr` asks for one value: the system description, 1.3.6.1.2.1.1.1.0.

**Fix:** switch SNMP off or use version 3 with a user and encryption, and allow it only from the management network.

</details>

> **The lesson:** the tools found the doors. You found the flags. That difference is the job.
