# Week 10 · Recon toolkit: Questions

Answer from memory first, then open each level.

## Basic

<details><summary>1. Name the five steps of the pipeline in order.</summary>

Ports, services, web profile, content discovery, then report and diff. Each step uses the answer from the one before.
</details>

<details><summary>2. Why scan all ports first and versions second?</summary>

Finding an open port takes one or two packets. A version probe takes a real conversation. Doing versions on only the open ports turns 65535 slow checks into one or two.
</details>

<details><summary>3. What are the two conditions the scope guard checks?</summary>

The name must be in `scope.txt`, and it must resolve to a private address. The second one catches a listed name that suddenly points at a public machine.
</details>

## Mid

<details><summary>4. The report shows no paths for port 80. Give two different reasons.</summary>

Nothing was found, or the step **failed** (ffuf missing, timeout, word list not there). The toolkit puts failed steps under "Incomplete run" so that you can tell them apart.
</details>

<details><summary>5. nmap says port 3000 is "ppp". Why, and how does the toolkit handle it?</summary>

nmap looked up the port number in its table because its probes did not recognise the program. That is a guess, so the report says *not confirmed*. The toolkit then sends a normal HTTP request to the port. If the answer is HTTP, it is a web server, whatever nmap called it.
</details>

<details><summary>6. Your diff says five findings are gone. What do you check before you say "fixed"?</summary>

Whether the port is still open, whether any line starts with `?`, and whether both runs used the same word list. A stopped server or a failed step also makes findings disappear.
</details>

## Advanced

<details><summary>7. The guard passes the checked address to nmap, not the name. What attack does that stop?</summary>

A **time of check to time of use** gap. If the tool checked the name and nmap looked it up again, the answer could change in between (DNS rebinding). Scanning the exact address that was checked closes that gap.
</details>

<details><summary>8. Why does the toolkit call programs with a list of arguments, not one text line?</summary>

A text line goes through a shell, so a value such as `x; rm -rf /` would run a second command. A list goes straight to the program: every item stays one argument. It is the same idea as a prepared statement in a database.
</details>

<details><summary>9. A web page's title is `<img src=x onerror=...>`. Who could that hurt, and what stops it?</summary>

You, the person who opens the report. The target writes the title, so it is untrusted. The toolkit removes control codes and escapes the special characters before the text reaches the Markdown file.
</details>

<details><summary>10. How would an attacker avoid who_scanned.py, and what would you add?</summary>

Go slowly (fewer than 30 missing paths a minute) or use many addresses. Add a longer window, such as distinct missing paths per hour, count by network block, or place a fake path that nobody should ever ask for (a honeypot path). Each change trades speed of alert against false alarms.
</details>

> Score yourself: Basic = you know the flow. Mid = you can read a report with doubt. Advanced = you can defend the design in an interview.
