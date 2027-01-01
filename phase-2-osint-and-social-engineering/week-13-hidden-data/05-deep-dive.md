# Week 13 · Hidden data in files: Deep dive (optional)

## Where EXIF sits inside a JPEG
A JPEG file is a row of **segments**. Each starts with `FF` and a type byte:
```
FF D8            start of the picture
FF E1  len ...   APP1: "Exif" and then the fields   <- the hidden layer
FF DB ...        tables for the compression
FF DA ...        the picture itself
FF D9            end
```
See it yourself:
```bash
od -A x -t x1z osint-defense/samples/new-warehouse.jpg | head -12
```
> ✅ **You should see** `Exif` near the start, in the text column on the right. `-t x1z` prints each byte in hexadecimal, with the text beside it.

Cleaning drops the `FF E1` segment. The picture data is not touched, so the quality does not change.

The fields inside are type, length and value again, the same pattern as SNMP in Week 11.

## The thumbnail trap
Some programs keep a small preview inside the EXIF data. If you crop or blur a photo and the program does not renew the preview, the preview still shows the **uncropped** picture. `-all=` removes it as well.

## Blurring is not deleting
Blurred or pixelated text can sometimes be read again, because the pattern still depends on the letters. Cover it with a solid box, then export to a **new** image. In a PDF, a black box may only lie on top of the text. Try to select the text under it.

## The architect's view

| Design | Result |
| --- | --- |
| "Everybody please clean your files" | works until the first busy day |
| A gate that blocks | works, and people ask for help |
| A pipeline that always re-creates images | works, and nobody has to think |

The third is best: re-encode every uploaded image on the server. It removes metadata, and also hidden attack code in a strange file.

## Where AI fits
A model that understands pictures can find what metadata tools cannot: a badge, a screen, a house number. Use a local model for private photos. The same skill helps an attacker to guess where a photo was taken, even with no location in it. So think about the **background** before you post.
