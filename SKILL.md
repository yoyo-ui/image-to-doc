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

## Clean redesign mode (PDF)
Use when the user wants the result to look like an original published file, not a scan.

- Design from zero in HTML and CSS. No crops or scraps of the scan.
- Keep the same page breaks, question order, numbering, colors and heading style. Copy the text exactly.
- Drop scan leftovers: cut-off lines, scanner stamps, viewer counters, headings with nothing under them. Tell the user what was dropped.
- Do not redraw publisher logos, ads or illustrations. Draw only generic shapes and add a plain source line.

Write a spec like `examples/clean.json`, then:

    python3 scripts/clean.py spec.json out.pdf

Needs Python with Playwright (Chromium) and Poppins (or a fallback font). It warns when a page overflows. Render the PDF and check every page before sending. This mode outputs PDF only; say so.
