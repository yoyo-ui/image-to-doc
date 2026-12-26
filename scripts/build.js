// Usage: node build.js spec.json out.docx
const fs = require('fs'), path = require('path'), d = require('docx');
const [specFile, out] = process.argv.slice(2);
const s = JSON.parse(fs.readFileSync(specFile, 'utf8'));
let o = s.orientation || 'auto';
const cols = Math.max(0, ...(s.tables || []).map(t => t.rows[0].length));
if (o === 'auto') o = cols > 7 ? 'landscape' : 'portrait';
const rtl = !!s.rtl, C = d.AlignmentType.CENTER;
const width = (o === 'landscape' ? 16838 : 11906) - 1360;
const font = s.font || 'Times New Roman';
const para = (text, x = {}) => new d.Paragraph({
  bidirectional: rtl, alignment: x.align, spacing: { after: x.after || 0 },
  indent: x.indent, children: [new d.TextRun({ text: String(text), font, rightToLeft: rtl,
    bold: x.bold, boldComplexScript: x.bold, size: x.size || 26, sizeComplexScript: x.size || 26,
    underline: x.underline ? {} : undefined })] });
const body = [];
for (const img of s.header_images || []) body.push(new d.Paragraph({ alignment: C, children: [
  new d.ImageRun({ type: 'png', data: fs.readFileSync(path.resolve(path.dirname(specFile), img.path)),
    transformation: { width: img.width, height: img.height } })] }));
for (const t of s.titles || []) body.push(para(t, { align: C, bold: true, underline: true, size: 32, after: 160 }));
for (const t of s.tables || []) {
  const n = t.rows[0].length, w = t.widths || Array(n).fill(1);
  const total = w.reduce((a, b) => a + b, 0), W = w.map(v => Math.floor(v * width / total));
  body.push(new d.Table({ visuallyRightToLeft: rtl, alignment: C, columnWidths: W,
    width: { size: W.reduce((a, b) => a + b, 0), type: 'dxa' },
    rows: t.rows.map((r, i) => new d.TableRow({ children: r.map((c, j) => new d.TableCell({
      width: { size: W[j], type: 'dxa' }, margins: { left: 100, right: 100 },
      children: [para(c, { align: C, bold: i === 0 })] })) })) }));
  body.push(para(''));
}
for (const t of s.signature || []) body.push(para(t, { align: C, bold: true, indent: { end: Math.floor(width * 0.6) } }));
const doc = new d.Document({ sections: [{ properties: { page: {
  size: { width: 11906, height: 16838, orientation: o },
  margin: { top: 720, bottom: 720, left: 680, right: 680 } } }, children: body }] });
d.Packer.toBuffer(doc).then(b => { fs.writeFileSync(out, b); console.log(out, o); });
