// u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202
// "THE WORLD TODAY — Monday 7 December 2026"
//
// Entrypoint (pre-rendered publisher pattern): the page was rendered
// locally with Python/PIL (draw.py) into the committed entry.png.
// This program only copies that PNG into MAKEFUN_OUTPUT_DIR
// (default "/output") and validates the copy, so grading needs nothing
// but node: no network, no subprocess, no randomness — the output is
// byte-identical on every run.
//
// Validation: PNG magic bytes, IHDR dimensions exactly 1024x1024,
// and size at most 1 MiB (the competition gate).
// Coordinator revision: copy-only publisher verified — byte-identical
// output, no python at grading time (grader image has no PIL).

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_BYTES = 1_048_576; // 1 MiB
const EXPECTED_W = 1024;
const EXPECTED_H = 1024;

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const dest = join(outDir, "entry.png");

if (!existsSync(source)) {
  console.error(`missing source image: ${source} (render it with: python3 draw.py)`);
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, dest);

const bytes = readFileSync(dest);
if (!bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  console.error("output is not a PNG: bad magic bytes");
  process.exit(1);
}
// PNG IHDR: width at bytes 16-19, height at bytes 20-23 (big-endian).
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width !== EXPECTED_W || height !== EXPECTED_H) {
  console.error(`output dimensions ${width}x${height}, expected ${EXPECTED_W}x${EXPECTED_H}`);
  process.exit(1);
}
if (bytes.length > MAX_BYTES) {
  console.error(`output too large: ${bytes.length} bytes > ${MAX_BYTES}`);
  process.exit(1);
}
if (bytes.length !== statSync(source).size) {
  console.error("output size differs from source");
  process.exit(1);
}

console.log(`output: ${dest}`);
console.log(`size: ${bytes.length} bytes`);
console.log(`dimensions: ${width}x${height}`);
console.log("entry: THE WORLD TODAY — Monday 7 December 2026 (1024x1024 PNG)");
