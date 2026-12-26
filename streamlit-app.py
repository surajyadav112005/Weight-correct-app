<!DOCTYPE html>
<html lang="hi">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>PDF Upload & Change Tool</title>
  <script src="https://unpkg.com/pdf-lib@1.17.1/dist/pdf-lib.min.js"></script>
  <style>
    * { box-sizing: border-box; font-family: system-ui, -apple-system, sans-serif; }
    body {
      margin: 0;
      padding: 24px;
      background: #0f172a;
      color: #e2e8f0;
      display: flex;
      justify-content: center;
    }
    .card {
      width: 100%;
      max-width: 640px;
      background: #1e293b;
      border: 1px solid #334155;
      border-radius: 14px;
      padding: 24px;
    }
    h2 { margin: 0 0 16px; font-size: 20px; }
    .upload-btn {
      display: inline-block;
      padding: 12px 18px;
      background: #2563eb;
      color: #fff;
      border-radius: 10px;
      cursor: pointer;
      font-weight: 600;
    }
    .upload-btn:hover { background: #1d4ed8; }
    input[type="file"] { display: none; }
    .file-info {
      margin-top: 10px;
      font-size: 14px;
      color: #94a3b8;
    }
    #changeSection {
      display: none;
      margin-top: 20px;
      padding-top: 18px;
      border-top: 1px solid #334155;
    }
    label { display: block; margin-bottom: 8px; font-size: 14px; color: #cbd5e1; }
    textarea {
      width: 100%;
      min-height: 120px;
      padding: 12px;
      border-radius: 10px;
      border: 1px solid #475569;
      background: #0f172a;
      color: #f8fafc;
      font-size: 14px;
      resize: vertical;
    }
    .hint {
      font-size: 12px;
      color: #94a3b8;
      margin-top: 6px;
      line-height: 1.5;
    }
    .actions {
      margin-top: 14px;
      display: flex;
      gap: 10px;
      flex-wrap: wrap;
    }
    button {
      padding: 11px 16px;
      border: none;
      border-radius: 10px;
      font-weight: 600;
      cursor: pointer;
      background: #16a34a;
      color: #fff;
    }
    button:hover { background: #15803d; }
    .status {
      margin-top: 12px;
      font-size: 13px;
      color: #4ade80;
      white-space: pre-wrap;
    }
  </style>
</head>
<body>
  <div class="card">
    <h2>PDF अपलोड और बदलाव</h2>

    <label class="upload-btn" for="pdfInput">PDF अपलोड करें</label>
    <input id="pdfInput" type="file" accept="application/pdf,.pdf" />
    <div class="file-info" id="fileInfo">अभी कोई PDF नहीं चुनी गई है।</div>

    <div id="changeSection">
      <label for="changesBox">PDF में क्या-क्या बदलना है? (हर लाइन में एक बदलाव)</label>
      <textarea
        id="changesBox"
        placeholder="उदाहरण:
page1: Invoice #101 -> Invoice #202
note: Paid in full
watermark: DRAFT"
      ></textarea>
      <div class="hint">
        • <b>pageN: पुराना -> नया</b> : पेज N पर पुराना टेक्स्ट ढककर (white box) नया टेक्स्ट लिखेगा (केवल ASCII/English टेक्स्ट के लिए)।<br />
        • <b>note: टेक्स्ट</b> : पहले पेज पर ऊपर एक नया नोट जोड़ देगा।<br />
        • <b>watermark: शब्द</b> : सभी पेजों पर हल्का वॉटरमार्क डालेगा।
      </div>

      <div class="actions">
        <button id="applyBtn" type="button">बदलाव लागू करें और PDF डाउनलोड करें</button>
      </div>
      <div class="status" id="status"></div>
    </div>
  </div>

  <script>
    const pdfInput = document.getElementById("pdfInput");
    const fileInfo = document.getElementById("fileInfo");
    const changeSection = document.getElementById("changeSection");
    const changesBox = document.getElementById("changesBox");
    const applyBtn = document.getElementById("applyBtn");
    const statusEl = document.getElementById("status");

    let uploadedBytes = null;
    let uploadedName = "updated.pdf";

    pdfInput.addEventListener("change", async (e) => {
      const file = e.target.files?.[0];
      if (!file) return;

      uploadedName = file.name.replace(/\.pdf$/i, "") + "_changed.pdf";
      uploadedBytes = await file.arrayBuffer();

      fileInfo.textContent = `अपलोड हो गई: ${file.name} (${(file.size / 1024).toFixed(1)} KB)`;
      changeSection.style.display = "block";
      statusEl.textContent = "";
    });

    applyBtn.addEventListener("click", async () => {
      if (!uploadedBytes) return;

      try {
        statusEl.textContent = "PDF प्रोसेस हो रही है...";
        const { PDFDocument, rgb, StandardFonts, degrees } = PDFLib;
        const pdfDoc = await PDFDocument.load(uploadedBytes);
        const font = await pdfDoc.embedFont(StandardFonts.Helvetica);
        const pages = pdfDoc.getPages();

        const lines = changesBox.value
          .split("\n")
          .map((l) => l.trim())
          .filter(Boolean);

        for (const line of lines) {
          const lower = line.toLowerCase();

          if (lower.startsWith("note:")) {
            const text = line.slice(5).trim();
            const p = pages[0];
            const { height } = p.getSize();
            p.drawRectangle({
              x: 36,
              y: height - 55,
              width: 520,
              height: 28,
              color: rgb(1, 1, 0.85),
            });
            p.drawText(text, {
              x: 44,
              y: height - 46,
              size: 12,
              font,
              color: rgb(0, 0, 0),
            });
          } else if (lower.startsWith("watermark:")) {
            const wm = line.slice(10).trim();
            for (const p of pages) {
              const { width, height } = p.getSize();
              p.drawText(wm, {
                x: width * 0.25,
                y: height * 0.45,
                size: 48,
                font,
                color: rgb(0.85, 0.85, 0.85),
                rotate: degrees(35),
                opacity: 0.4,
              });
            }
          } else if (/^page\d+:/i.test(line) && line.includes("->")) {
            const pageNum = parseInt(line.match(/^page(\d+):/i)[1], 10) - 1;
            const afterColon = line.split(":")[1];
            const [, newTextRaw] = afterColon.split("->");
            const newText = (newTextRaw || "").trim();
            const p = pages[pageNum];
            if (p && newText) {
              const { height } = p.getSize();
              p.drawRectangle({
                x: 40,
                y: height - 120,
                width: 300,
                height: 24,
                color: rgb(1, 1, 1),
              });
              p.drawText(newText, {
                x: 44,
                y: height - 113,
                size: 12,
                font,
                color: rgb(0, 0, 0),
              });
            }
          }
        }

        const outBytes = await pdfDoc.save();
        const blob = new Blob([outBytes], { type: "application/pdf" });
        const url = URL.createObjectURL(blob);

        const a = document.createElement("a");
        a.href = url;
        a.download = uploadedName;
        a.click();
        URL.revokeObjectURL(url);

        statusEl.textContent = `तैयार! "${uploadedName}" डाउनलोड हो गई है।`;
      } catch (err) {
        statusEl.textContent = "एरर: " + err.message;
      }
    });
  </script>
</body>
</html>
