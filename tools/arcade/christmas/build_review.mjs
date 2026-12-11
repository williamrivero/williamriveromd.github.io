import { PACKS, SOURCES } from "../../../functions-lib/arcade/questions.js";
import fs from "node:fs";
const esc = (s) =>
  String(s ?? "").replace(
    /[&<>"']/g,
    (c) =>
      ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[
        c
      ],
  );
let md =
  "# Christmas Live! — clinical question review\n\nPublication approved by Dr. Rivero on December 12, 2026, after preview. Fictional situations for learning; follow the individual care plan or unit protocol. These party quizzes are not competency assessments.\n\nPatient: 12 scored questions and 2 polls. Staff: 16 scored questions and 2 polls. No speed bonuses. Each question below includes its answer, teaching point, and reference.\n";
let html = "";
for (const [id, p] of Object.entries(PACKS)) {
  md += `\n## ${p.title}\n`;
  html += `<section><p class="eyebrow">${esc(p.audience)}</p><h2>${esc(p.title)}</h2>`;
  for (const [i, q] of p.questions.entries()) {
    const source = SOURCES[q.source];
    const answer =
      q.correct === null
        ? "Unscored preference poll"
        : `${String.fromCharCode(65 + q.correct)}. ${q.options[q.correct]}`;
    md += `\n### ${i + 1}. ${q.prompt}\n\n${q.options.map((s, j) => `${String.fromCharCode(65 + j)}. ${s}`).join("\n")}\n\n**Answer:** ${answer}\n\n**Teaching point:** ${q.explanation}\n\n**Points:** ${q.points}${source ? `\n\n**Source:** [${source.title}](${source.url})` : ""}\n`;
    html += `<article><p class="eyebrow">${esc(q.round)} · ${q.points} ${q.points === 1 ? "point" : "points"}</p><h3>${i + 1}. ${esc(q.prompt)}</h3><ol type="A">${q.options.map((s, j) => `<li ${j === q.correct ? 'class="correct"' : ""}>${esc(s)}${j === q.correct ? " ✓" : ""}</li>`).join("")}</ol><p><strong>${q.correct === null ? "No correct answer." : "Teaching point:"}</strong> ${esc(q.explanation)}</p>${source ? `<a href="${esc(source.url)}">${esc(source.title)}</a>` : ""}</article>`;
  }
  html += "</section>";
}
fs.mkdirSync("docs/arcade", { recursive: true });
fs.writeFileSync("docs/arcade/christmas-question-review.md", md);
fs.writeFileSync(
  "docs/arcade/christmas-question-review.html",
  `<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Christmas Live! Question Review</title><style>body{font:18px/1.6 system-ui,sans-serif;max-width:920px;margin:40px auto;padding:0 24px;color:#153737;background:#f3f7f4}header{border-bottom:2px solid #175a45;padding-bottom:24px}h1{font-size:42px;line-height:1.1}h2{line-height:1.2}h3{font-size:21px;line-height:1.4}article{background:#fff;border:1px solid #b0c5ba;border-radius:16px;padding:24px;margin:20px 0;break-inside:avoid}.eyebrow{font-size:13px;text-transform:uppercase;letter-spacing:.12em;color:#48635c}a{color:#165c47;overflow-wrap:anywhere}.correct{font-weight:750;color:#165c47}li{padding:5px 0}section{margin-top:40px}header img{width:200px}@media print{body{font-size:12px;background:white}article{padding:14px}header img{width:150px}}</style><header><img src="../../brand/care-loop-v2/master/rcm-horizontal-color.svg" alt="Renal Care Matters"><p class="eyebrow">RENAL ARCADE · PUBLICATION APPROVED · DECEMBER 12, 2026</p><h1>Christmas Live!<br>Question review</h1><p>12 patient questions + 16 staff questions, with two unscored crowd votes per game. Correct answers are highlighted. Fictional situations for learning; follow the individual care plan or unit protocol.</p><p>These are inclusive party quizzes, not competency assessments. Staff challenge questions award two points; other scored questions award one. There are no speed bonuses.</p></header>${html}</html>`,
);
console.log("Built question review: Markdown and printable HTML.");
