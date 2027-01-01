# Week 16 · Paper trail: Hunt (fix the company)

Work only on your copy, `osint-defense/private/northgate/`. Measure after each change:
```bash
python3 labs/paper-trail/case.py left osint-defense/private/northgate
```
> ✅ **You start at** `8 of 8 facts are still public`.

## The tasks
- [ ] **1.** Change the texts. They must still do their **job**: the advert must still find a good person, and the team page must still be friendly.
- [ ] **2.** Repair the DNS records.
- [ ] **3.** Clean the photo and the price list.
- [ ] **4.** Get as low as you honestly can. One fact will stay. Which one, and why?
- [ ] **5.** For the fact that stays: write what the company must do **in place of** deleting it.

Use any editor, for example `nano <file>`.

## Hints

<details><summary>Hint for 1</summary>

Keep the skill, drop the product version: "You know how to run a VPN." Keep the face, drop the duty: "Asha Rao, Head of Finance." Post about a trip **after** it.

</details>

<details><summary>Hint for 3</summary>

The photo: `metadata_gate.py --clean`, then replace the old one. The price list is a Word file, and there is no Word in Kali. For this exercise replace it with a plain text file. In real life, clean it in Word and export a new PDF.

</details>

<details><summary>Hint for 4</summary>

Week 9. Which of these sources can only grow?

</details>

<details><summary>A complete solution</summary>

```bash
cd osint-defense/private/northgate
sed -i 's/FortressGate VPN, version 9.1 (we plan to upgrade next year)/running a VPN for remote staff/' job-advert.md
sed -i 's/ Asha approves every supplier payment.//' website.md
sed -i '/^\*\*2 January/d' social-posts.md
rm forum-question.md
sed -i -e 's/~all/-all/' -e 's/p=none/p=reject; np=reject; rua=mailto:dmarc@northgate.example/' dns.txt
python3 ../../metadata_gate.py --clean ../clean new-warehouse.jpg && mv ../clean/new-warehouse.jpg .
echo "NorthGate Office Supplies: price list" > price-list.txt && rm price-list.docx
cd - > /dev/null
python3 labs/paper-trail/case.py left osint-defense/private/northgate
python3 osint-defense/metadata_gate.py osint-defense/private/northgate
python3 osint-defense/mail_check.py northgate.example --zone osint-defense/private/northgate/dns.txt
```
> ✅ **You should see** `1 of 8 facts are still public`, no `STOP`, and `well protected`. 🎉

- `sed -i 's/old/new/'` replaces text inside the file. `'/pattern/d'` deletes a line.
- In real life `p=reject` comes at the **end** of the plan in Week 14, not on the first day.

</details>

<details><summary>Answer for 4 and 5</summary>

The **certificate log** stays. It is public for good, and nobody can delete an entry. So do not hide the name. Make it harmless: switch `old-vpn` off, or patch it and watch it. Then use a wildcard certificate for internal machines in future.

The forum question is similar: you can ask for its removal, but a search engine or an archive may have a copy. So the company should also treat the two machine names as **known**.

</details>

> **The lesson:** there are three answers to a public fact. **Remove** it, **change** what it describes, or **make a rule** that takes away its power. Good defenders use all three.
