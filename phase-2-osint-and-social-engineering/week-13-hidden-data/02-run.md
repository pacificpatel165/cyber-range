# Week 13 · Hidden data in files: Run (the mission)

> **Scope:** the training samples and your own files.
> **Window:** **Kali**, because `exiftool` is there. Nothing touches the network.
> ```bash
> cd ~/MyWorkSpace/AI_Projects/Cyber-Range && bash labs/range-up.sh && bash labs/attack.sh
> ```

---

## Contents

- [Part A: read the hidden layer (~10 min)](#part-a-read-the-hidden-layer-10-min)
  - [A1. A photo](#a1-a-photo)
  - [A2. A document](#a2-a-document)
  - [A3. Look inside without a special tool](#a3-look-inside-without-a-special-tool)
- [Part B: clean it, then prove it (~10 min)](#part-b-clean-it-then-prove-it-10-min)
  - [B1. Ask the gate](#b1-ask-the-gate)
  - [B2. Clean a copy of the photo](#b2-clean-a-copy-of-the-photo)
  - [B3. Why not the document?](#b3-why-not-the-document)
- [Part C: your own files (~8 min)](#part-c-your-own-files-8-min)
- [Part D: the defender's side (~3 min)](#part-d-the-defenders-side-3-min)
- [What "done" looks like](#what-done-looks-like)

---

**🎬 Watch it first (about 25 seconds), then type it yourself**

![Terminal replay. Week 13: find it, clean it, check again](img/replay.gif)

_Shortened replay of the key commands. Your output will differ in detail._

## Part A: read the hidden layer (~10 min)

### A1. A photo
```bash
exiftool osint-defense/samples/new-warehouse.jpg | less
exiftool -gps:all -artist -serialnumber -datetimeoriginal osint-defense/samples/new-warehouse.jpg
```
- Without options, `exiftool` prints every field it knows. Press `q` to leave.
- `-gps:all` prints only the location group. The other names pick single fields.

> ✅ **You should see** a position in New Delhi, a person's name, a serial number and a date. The picture itself shows none of this.

**Why the serial number matters:** it is the same in every photo from that camera. It can join an anonymous photo to a signed one.

### A2. A document
```bash
exiftool -creator -lastmodifiedby -company -template osint-defense/samples/price-list.docx
```
> ✅ **You should see** `asha.rao`, `vikram.shah` and `\\FS-DEL-02\templates\pricelist.dotx`.

Read it as an attacker: login names are *first name, dot, last name*. There is a file server called `FS-DEL-02`, probably in Delhi. Two facts for an attack, from a price list.

### A3. Look inside without a special tool
A `.docx` file is a ZIP archive:
```bash
python3 -m zipfile -l osint-defense/samples/price-list.docx
```
> ✅ **You should see** `docProps/core.xml` and `docProps/app.xml`. That is where the hidden layer lives.

---

## Part B: clean it, then prove it (~10 min)

### B1. Ask the gate
```bash
python3 osint-defense/metadata_gate.py osint-defense/samples/; echo "exit code: $?"
```
> ✅ **You should see** `STOP` for two files, the reason for each field, and exit code `1`. A script can use that code to block an upload.

### B2. Clean a copy of the photo
```bash
mkdir -p osint-defense/private
python3 osint-defense/metadata_gate.py --clean osint-defense/private/clean osint-defense/samples/new-warehouse.jpg
python3 osint-defense/metadata_gate.py osint-defense/private/clean; echo "exit code: $?"
```
> ✅ **You should see** `cleaned copy`, then `ok` and exit code `0`. 🎉 The original is unchanged. Never clean your only copy.

Inside, it runs this:
```
exiftool -q -all= -tagsfromfile @ -Orientation -o <copy> -- <photo>
```

| Part | Meaning |
| --- | --- |
| `-all=` | set every field to nothing |
| `-tagsfromfile @ -Orientation` | keep one harmless field, so that the photo is not shown sideways |
| `-o <copy>` | write to a new file |
| `--` | everything after this is a file name, even if it starts with a dash |

### B3. Why not the document?
```bash
python3 osint-defense/metadata_gate.py --clean osint-defense/private/clean osint-defense/samples/price-list.docx
```
> ✅ **You should see** that this type needs its own program.

| Type | How to clean it |
| --- | --- |
| Word, Excel, PowerPoint | File, Info, Check for Issues, **Inspect Document**. Then check again with the gate |
| LibreOffice | File, Properties: untick "Apply user data" and press **Reset Properties** |
| PDF (Portable Document Format) | Clean the **source** file, then export again. `exiftool` only hides PDF fields, and they can be brought back |

Menu names change between versions.

---

## Part C: your own files (~8 min)
In a second, normal **WSL** tab, collect copies of **three files you once published**. Windows files are under `/mnt/c/Users/`.
```bash
mkdir -p osint-defense/private/mine
cp "/mnt/c/Users/<you>/Documents/<file>" osint-defense/private/mine/
```
Then in **Kali**:
```bash
python3 osint-defense/metadata_gate.py osint-defense/private/mine
```
> ✅ **Write in your notes** only the **kind** of data you found, not the data.

Many social platforms remove these fields when you upload a photo. Mail attachments, cloud links and your own website usually do not. Do not rely on somebody else's clean-up.

---

## Part D: the defender's side (~3 min)
What does it look like when somebody collects your documents? In the web log you see one visitor who downloads **every** PDF and DOCX, and looks at no normal page. That is rare for a customer, and it is worth an alert. You can count it the same way as `who_scanned.py` counts missing paths.

---

## What "done" looks like
You can read the hidden layer, clean a photo and prove it, and you know that documents and PDFs need their own way.
