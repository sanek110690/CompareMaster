// Проверка лимитов Google Play для docs/STORE_LISTING*.md (одноразовый).
// Лимиты: short ≤ 80, full ≤ 4000, release notes ≤ 500 символов
// (включая пробелы и переводы строк).
// Запуск: node scripts/check-store-listing.mjs [путь ...]
//         (без аргументов - все файлы docs/STORE_LISTING*.md)
import fs from "node:fs";

const defaultFiles = fs
  .readdirSync("docs")
  .filter((f) => /^STORE_LISTING.*\.md$/.test(f))
  .sort()
  .map((f) => `docs/${f}`);
const files = process.argv.slice(2).length ? process.argv.slice(2) : defaultFiles;

let failed = false;
for (const file of files) {
  console.log(`── ${file}`);
  const lines = fs.readFileSync(file, "utf8").split(/\r?\n/);
  const blocks = [];
  let buf = null;
  for (const ln of lines) {
    if (ln.trim() === "```") {
      if (buf === null) buf = [];
      else { blocks.push(buf.join("\n")); buf = null; }
      continue;
    }
    if (buf !== null) buf.push(ln);
  }

  // Release notes есть только в classic (первый релиз остальных ещё не писан).
  const labels = ["notes RU", "notes EN", "short RU", "short EN", "full RU", "full EN"];
  const limits = [500, 500, 80, 80, 4000, 4000];
  if (blocks.length !== 6 && blocks.length !== 4) {
    console.error("  Ожидалось 4 или 6 блоков, найдено:", blocks.length);
    failed = true;
    continue;
  }
  const use = labels.slice(labels.length - blocks.length);
  const lim = limits.slice(limits.length - blocks.length);
  blocks.forEach((b, i) => {
    const ok = b.length <= lim[i];
    if (!ok) failed = true;
    console.log(`  ${use[i]}: ${b.length} симв. (лимит ${lim[i]}) -> ${ok ? "OK" : "OVER!"}`);
    console.log(`   «${b.slice(0, 60)}${b.length > 60 ? "…" : ""}»`);
  });
}
if (failed) process.exitCode = 1;
