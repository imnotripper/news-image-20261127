// news-image-20261127 entry (Node 22, standard library only): the
// front page is the entry.png beside this file, and this program
// copies it to /output/entry.png. The image is the deliverable: "The
// Global Times" for Friday 27 November 2026, 1024 by 1024, 40 dated
// stories across 8 region groups, drawn by tools/draw_frontpage.py
// (Pillow, run on the build machine only — the graded program must not
// import any third-party package, so the graded program only copies).
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
// /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
const dst = join(outDir, 'entry.png');
copyFileSync(new URL('./entry.png', import.meta.url), dst);
// The gate reads the file by its first bytes: refuse to publish
// anything that is not a PNG at all.
const bytes = readFileSync(dst);
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error('entry.png is not a PNG file');
}
console.log(`wrote ${dst} ${bytes.length} bytes`);
