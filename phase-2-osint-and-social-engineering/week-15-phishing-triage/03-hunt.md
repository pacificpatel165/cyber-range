# Week 15 · Phishing triage: Hunt (your turn)

## The tasks
- [ ] **1. A false alarm.** Change one harmless thing in a **copy** of mail 2, so that the tool gives a warning. Why is that a problem in real life?
- [ ] **2. Without your list.** Run mail 3 with no `--trusted`. What is lost?
- [ ] **3. The forged result.** Run mail 6 without `--my-server`, after you moved the attacker's line to the top. What happens?
- [ ] **4. Another channel.** A caller says: "This is your bank. Read me the code we just sent." Write the **one sentence** you say before you hang up.

## Hints

<details><summary>Hint for 1</summary>

Think of a normal sentence with a word from the list `LURES` in `phish_triage.py`.

</details>

<details><summary>Answers</summary>

**1.** Add "The driver needs to know today: is it urgent?" to a copy of mail 2. The tool says *check by another channel*. Too many false alarms, and people stop reading them. So a warning must be rare and must say **why**.

**2.** Only the pressure words are left, so the result falls from *likely phishing* to *check by another channel*. A look-alike can only be found if you know what the real name is. A company must give its tools a list of partners.

**3.**
```bash
python3 - <<'E'
s = open("osint-defense/samples/mail-6.eml").read()
good = "Authentication-Results: mail.sender.example; spf=pass; dkim=pass; dmarc=pass\n"
open("/tmp/forged.eml", "w").write(good + s.replace(good, ""))
E
python3 osint-defense/phish_triage.py /tmp/forged.eml
python3 osint-defense/phish_triage.py /tmp/forged.eml --my-server mx.northgate.example
```
The first run loses the two failed checks, because it believed the attacker. The second run finds them again. **Never trust a result that the other side could have written.**

**4.** For example: "I will call you back on the number on my card." Then hang up and do it. A real bank never asks for that code.

</details>

> **The lesson:** you now have three layers: the records (Week 14), the tool (this week) and the rule. The attacker must get through all three.
