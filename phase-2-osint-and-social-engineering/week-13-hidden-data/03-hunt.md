# Week 13 · Hidden data in files: Hunt (your turn)

## The tasks
- [ ] **1. Plant and find.** Add a comment and a location to a **copy** of the training photo. Does the gate catch both?
- [ ] **2. Fool the gate.** Find a field the gate does **not** check, and put a name in it. This is how you learn the limits of a tool.
- [ ] **3. A gate for Git.** Stop a commit when a photo with metadata is in it.

## Hints

<details><summary>Hint for 1</summary>

```bash
cp osint-defense/samples/new-warehouse.jpg /tmp/t.jpg
exiftool -overwrite_original -UserComment="call Asha" -GPSLatitude=1 -GPSLongitude=2 /tmp/t.jpg
```

</details>

<details><summary>Hint for 2</summary>

Open `metadata_gate.py` and read the list `ASK`. Anything that is not in it goes through. `exiftool -listw` shows the names of all fields that can be written. There are thousands.

</details>

<details><summary>Answer for 2</summary>

```bash
python3 osint-defense/metadata_gate.py --clean /tmp/c osint-defense/samples/new-warehouse.jpg
exiftool -overwrite_original -Copyright="Vikram Shah" /tmp/c/new-warehouse.jpg
python3 osint-defense/metadata_gate.py /tmp/c        # says ok
```
A list of **bad** fields is never complete. The cleaning step uses the opposite idea: remove **everything**, then put back only what is needed. Prefer that idea in your own designs.

</details>

<details><summary>Answer for 3</summary>

`exiftool` must be installed in WSL: `sudo apt install libimage-exiftool-perl`. Then put this in `.git/hooks/pre-commit`, and make it executable:
```bash
#!/usr/bin/env bash
mapfile -d '' files < <(git diff --cached --name-only --diff-filter=AM -z -- '*.jpg' '*.jpeg' '*.png' '*.docx' '*.pdf')
[ ${#files[@]} -eq 0 ] || python3 osint-defense/metadata_gate.py "${files[@]}"
```
`--cached` means "what is about to be committed", and `-z` keeps file names with spaces in one piece. If you already have a hook from Week 12, put both checks in one file.

</details>

> **The lesson:** remove everything and allow a little, in place of allowing everything and removing a little. The same idea protects firewalls, web apps and files.
