# Week 10 · Recon toolkit: Hunt (your turn)

You add to the tool. Work through these in order. Each one is small.

## The tasks
- [ ] **1. Break the detector's rival.** Change the `User-Agent` text in one ffuf command, scan `cr-dvwa` by hand, and show that `who_scanned.py` still catches it.
- [ ] **2. Write your own finding rule.** Juice Shop answers `500` on `/rest` and `/api`. Make the report say so, in a file of your own: `recon-toolkit/my_rules.py`.
- [ ] **3. Test your rule** on a saved run, with **no new scan**.
- [ ] **4. Think:** which finding in your report would you fix first, and why? One sentence.

> Keep your code in `my_rules.py`. A sync overwrites `recon.py`, but never a file that only you have.

## Hints

<details><summary>Hint 1: a different name for ffuf</summary>

In Kali, `-H` sets a header:
```bash
ffuf -s -u http://cr-dvwa/FUZZ -w /opt/seclists/Discovery/Web-Content/common.txt -fc 404 -H "User-Agent: Mozilla/5.0"
```
Then run Part D again.

</details>

<details><summary>Hint 2: the shape of a rule</summary>

The toolkit calls `rules(d)`, where `d` is one saved run. Each rule gives back four texts: the step it came from, what you found, the evidence, and the fix.
```python
def rules(d):
    out = []
    for port, content in d["content"].items():
        ...   # look through content["paths"]; each has "path", "status" and "size"
    return out
```
See the data first: `python3 -m json.tool $(ls -t loot/recon/cr-juice/*.json | head -1) | less`

</details>

<details><summary>Hint 3: try it without scanning</summary>

```bash
python3 recon-toolkit/recon.py report $(ls -t loot/recon/cr-juice/*.json | head -1) | head -20
```
`report` builds the Markdown again from saved data. This is why the raw answers are kept.

</details>

<details><summary>Answer check</summary>

```python
"""My own findings."""


def rules(d):
    out = []
    for port, content in d["content"].items():
        broken = [p["path"] for p in content["paths"] if p["status"] >= 500]
        if broken:
            out.append((f"content:{port}", "The server breaks on a simple request",
                        f"port {port}: {', '.join(broken[:5])}",
                        "Handle bad input with a 4xx answer, and show no error details"))
    return out
```
**Why it matters:** a 500 means the code did not expect your request. That is where Phase 5 will look for injection.

**Task 1:** still caught, because the detector counts missing paths, not names.

**Task 4:** there is no single right answer. A good one names the damage. For example: `/config` first, because it can hand out database settings, and the missing headers later, because they only help another attack.

</details>

> **The lesson:** a tool you can extend is worth more than a tool with more features. You now own one.
