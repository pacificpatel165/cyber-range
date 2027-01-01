# Week 13 · Hidden data in files: Brief

_5-minute read. Then go to `02-run.md`._

---

## Contents

- [The idea in one line](#the-idea-in-one-line)
- [Why this leaks so often](#why-this-leaks-so-often)
- [The terrain: one file, several layers](#the-terrain-one-file-several-layers)
- [Networking analogy](#networking-analogy)
- [What you'll do this week](#what-youll-do-this-week)
- [Scope guard](#scope-guard)

---

## The idea in one line
A photo or a document carries a second, hidden story: **who** made it, **where**, **when** and on **which machine**.

![A photo and a document, with what they show and what they hide](img/hidden-layer.svg)

> 👉 **[Visual recap](visual-lesson.html)**: one story in six steps, quick patterns and the words. Open it in a browser or with VS Code Live Preview.

## Why this leaks so often
Nobody sees it, so nobody removes it. The person who uploads the price list looks at the prices. An attacker looks at the author field, and learns how login names are built in your company.

## The terrain: one file, several layers

| Layer | In a photo | In an office document |
| --- | --- | --- |
| What you see | the picture | the text |
| Metadata, "data about the data" | EXIF (Exchangeable Image File Format): place, time, camera | author, last editor, company, template path |
| Forgotten content | a badge or a screen in the background | comments, tracked changes, hidden sheets |

A tool can clean the second layer. Only your **eyes** can check the first and the third.

## Networking analogy
It is the difference between a packet's **payload** and its **headers**. You encrypted the payload, and the headers still say who talked to whom, and when.

## What you'll do this week
- Read the hidden layer of a photo and a document.
- Clean a photo, and prove that it is clean.
- Learn which file types a tool **cannot** clean for you.
- Put a gate in front of publishing.

## Scope guard
Use the two training files and your **own** files. Do not use metadata to find out where another person lives or was. If you receive a file that contains such data, tell the sender.
