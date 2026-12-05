// news-image-20261205 — "The World Today": a newspaper front page summing up
// the world news of Saturday 5 December 2026, drawn by render.py into
// entry.png. This program copies that image to the grader's output dir.
// Deterministic: the same bytes every run. Standard library only.
// The program only ever writes entry.png; it never deletes or empties
// the output directory (the grader mounts /output itself).
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
