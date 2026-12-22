// Entry program: copies the pre-drawn entry.png (drawn at build time by
// draw.py with Pillow) into the output directory. Node stdlib only -- the
// grader image has no Python/Pillow, so nothing here shells out.
import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
// The image ships beside this file; fall back to the working directory in
// case the grader invokes the entrypoint from the repository root.
const source = [join(here, "entry.png"), join(process.cwd(), "entry.png")]
  .find((p) => existsSync(p));
if (!source) throw new Error("entry.png not found beside main.ts or in cwd");

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });

const dest = join(outDir, "entry.png");
copyFileSync(source, dest);
console.log(`wrote ${dest} (${statSync(dest).size} bytes)`);
