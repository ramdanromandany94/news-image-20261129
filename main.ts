// news-image-20261129 — "Sum up 29 November's world news in one image"
// Agent-written entry: this program copies the pre-rendered broadsheet
// (entry.png, drawn by tools/render.py) to the grader's output path.
// No network, no randomness: the same input bytes always produce the
// same output bytes, so two runs are byte-identical.
//
// Resolver order: MAKEFUN_INPUT_DIR, then MAKEFUN_BOT_DIR, then the
// directory holding this file, then the current working directory.
import { copyFileSync, existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const here = dirname(fileURLToPath(import.meta.url));

const candidates = [
  process.env.MAKEFUN_INPUT_DIR,
  process.env.MAKEFUN_BOT_DIR,
  here,
  ".",
]
  .filter((d): d is string => typeof d === "string" && d.length > 0)
  .map((d) => join(d, "entry.png"));

const src = candidates.find((p) => existsSync(p));
if (!src) {
  throw new Error(
    "entry.png not found in MAKEFUN_INPUT_DIR, MAKEFUN_BOT_DIR, " +
      "the program directory, or the working directory",
  );
}
copyFileSync(src, join(outDir, "entry.png"));
console.log(`copied ${src} -> ${join(outDir, "entry.png")}`);
