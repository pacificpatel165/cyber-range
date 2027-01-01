# Week 16 · Paper trail: Run (the exam)

> **Scope:** the invented company NorthGate, in `labs/paper-trail/`.
> **Window:** **Kali**, because `exiftool` is there. Nothing touches the network.
> ```bash
> cd ~/MyWorkSpace/AI_Projects/Cyber-Range && bash labs/range-up.sh && bash labs/attack.sh
> ```
> **Spoiler:** do not read the code of `labs/paper-trail/case.py`.

---

## Contents

- [Part A: open the case (~4 min)](#part-a-open-the-case-4-min)
- [Part B: find the eight facts (~15 min)](#part-b-find-the-eight-facts-15-min)
- [Part C: join the facts (~8 min)](#part-c-join-the-facts-8-min)
- [Part D: fix it (~15 min)](#part-d-fix-it-15-min)
- [Part E: the one-page policy (~10 min)](#part-e-the-one-page-policy-10-min)
- [Part F: close Phase 2 (~4 min)](#part-f-close-phase-2-4-min)
- [What "done" looks like](#what-done-looks-like)

---

**🎬 How the exam works (about 25 seconds, no answers)**

![Terminal replay. Week 16: how the exam works](img/replay.gif)

_Shortened replay. Your output will differ in detail._

**🎬 Watch it first (about 20 seconds), then type it yourself**

![Terminal replay. Week 16: how the exam works](img/replay.gif)

_Shortened replay of the key commands. Your output will differ in detail._

## Part A: open the case (~4 min)
```bash
ls labs/paper-trail/northgate/
python3 labs/paper-trail/case.py questions
```
> ✅ **You should see** eight files and eight questions.

Make a working copy. You will change it later:
```bash
mkdir -p osint-defense/private
cp -r labs/paper-trail/northgate osint-defense/private/northgate
```

---

## Part B: find the eight facts (~15 min)
Read each file, and use your tools. Check an answer like this:
```bash
python3 labs/paper-trail/case.py answer 1 "your answer"
```
Write down the **source** of each fact. Without a source it is only a claim.

| # | Fact | Source |
| --- | --- | --- |
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |
| 6 | | |
| 7 | | |
| 8 | | |

<details><summary>Hint: where to look, without the answers</summary>

Questions 1, 5, 6, 7 and 8 can be read in the text files. Question 2 is **inside** a file, not on the page (Week 13). Question 3 is in the certificate log (Week 9). Question 4 is in the DNS records (Week 14).

</details>

> ✅ **Six or more right?** Go on. **Fewer?** Open the hint and try again.

---

## Part C: join the facts (~8 min)
Now think like the thief, **for the owner's good**. Complete the three sentences, in general words:

1. "The best person to imitate or to avoid is ... because ..." (facts 5 and 6)
2. "A message would look real because ..." (facts 2 and 4)
3. "Besides the money, the computers are in danger because ..." (facts 1, 3, 7 and 8)

<details><summary>One good answer: open after you wrote yours</summary>

1. Asha approves every payment, and everybody can read when she is away and "hard to reach". In those days a request cannot be checked with her, and the others are under pressure.
2. Login names follow a known pattern, so mail addresses are easy to guess. And DMARC only watches, so a fake mail with NorthGate's own name is still delivered.
3. An old VPN (Virtual Private Network) machine may still be running, the product version is known, and so are the names of the file server and the backup. Whoever gets in knows where to go first.

**The cheapest break:** not one of the eight facts, but a **rule**. If a payment always needs a call back and two people, sentences 1 and 2 lose their power, even if every fact stays public.

</details>

---

## Part D: fix it (~15 min)
Open **[03-hunt.md](03-hunt.md)**. You change your copy until as little as possible is left.

---

## Part E: the one-page policy (~10 min)
```bash
cp osint-defense/one-page-policy.md osint-defense/my-policy.md
```
Fill it in for NorthGate, or for your own family or business. Keep it to **one page**. This is the Phase 2 deliverable, and it may be public if it holds no private details.

> ✅ **Test it:** read it aloud to somebody who is not technical. If they ask "what does that mean?", change the sentence.

---

## Part F: close Phase 2 (~4 min)
Tick what is true:
- [ ] My next commit shows no private address (Week 12).
- [ ] I can clean a photo, and I know why a PDF is different (Week 13).
- [ ] I can say from two lines of text if a domain is easy to fake (Week 14).
- [ ] I have my one sentence for a strange call (Week 15).
- [ ] I know what cannot be taken back, and what to do in that case (Week 16).

Then set Weeks 12 to 16 to **Done** in `PROGRESS.md`, if they are.

**In the WSL window,** before you commit:
```bash
git status --short | grep private || echo "nothing private will be committed"
```

---

## What "done" looks like
Eight facts with sources, one chain, one fixed copy and one page that a small company could really use. **Phase 2 is complete.** Next is Phase 3: how web applications work, and Burp Suite.
