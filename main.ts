// News-image entry (Node 22, standard library only): the front page is the
// entry.png beside this file. The program validates the PNG and copies it to
// the harness output directory, so both runs write identical bytes.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, 'entry.png');
const png = readFileSync(src);

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!png.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error('entry.png is not a PNG file');
}
if (png.length > 1048576) {
  throw new Error('entry.png is over the 1 MiB limit');
}
const width = png.readUInt32BE(16);
const height = png.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  throw new Error('entry.png is over 1024x1024 pixels');
}
const IEND = Buffer.from([0x49, 0x45, 0x4e, 0x44]);
if (!png.subarray(png.length - 8, png.length - 4).equals(IEND)) {
  throw new Error('entry.png is truncated (no IEND chunk)');
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, 'entry.png'));
