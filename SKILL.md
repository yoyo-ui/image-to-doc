---
name: image-to-doc
description: Rebuild a photo or screenshot of a document (forms, order sheets, tables, Arabic or English) as an editable Word file plus PDF. Use when the user shares such an image and asks to rewrite, retype or convert it to Word/PDF.
---

# Image to Word + PDF

## 1. Ask the orientation first
Ask: **Portrait, Landscape, or Auto?** Skip only if the user already said.

Auto: if the image shows the whole page, match its shape. If it shows only part of a page (a screen crop), do not judge by the image's shape: use portrait, or landscape when a table has more than 7 columns.

## 2. Transcribe
- Crop and upscale small or unclear areas before reading them.
- Copy text, numbers and spelling exactly. Do not correct anything.
- Never guess unreadable text: leave it out and tell the user.
- Cut logos out of the image with Pillow. Use a white background for print.

## 3. Build
Write a spec like `examples/sample.json`, then:

    node scripts/build.js spec.json out.docx
    soffice --headless --convert-to pdf out.docx
    pdftoppm -png -r 80 out.pdf page

Needs Node with `docx`, LibreOffice and Poppler.

## 4. Check and deliver
Look at the rendered page: orientation, fit, column order, side of the signature. Send the PDF and the DOCX, and ask the user to verify names and numbers, especially in medical, money or legal documents.
