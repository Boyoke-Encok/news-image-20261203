// news-image-20261203 entry program (Node 22, standard library only).
// The entry image is the entry.png beside this file. This program checks it
// against the make.fun gate limits (PNG, at most 1 MiB, at most 1024x1024,
// whole file ending in IEND) and copies it to the output directory.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = fileURLToPath(new URL('.', import.meta.url));
const SRC = join(HERE, 'entry.png');
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;

const data: Buffer = readFileSync(SRC);
const problems: string[] = [];

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (data.length < 8 || !data.subarray(0, 8).equals(PNG_MAGIC)) {
  problems.push('entry.png does not start with the PNG signature');
}
if (data.length > MAX_BYTES) {
  problems.push(`entry.png is ${data.length} bytes (max ${MAX_BYTES})`);
}

let width = 0;
let height = 0;
if (data.length >= 24 && data.toString('ascii', 12, 16) === 'IHDR') {
  width = data.readUInt32BE(16);
  height = data.readUInt32BE(20);
  if (width > MAX_SIDE || height > MAX_SIDE) {
    problems.push(`entry.png is ${width}x${height} pixels (max ${MAX_SIDE}x${MAX_SIDE})`);
  }
  if (width < 1 || height < 1) {
    problems.push(`entry.png is ${width}x${height} pixels (min 1x1)`);
  }
} else {
  problems.push('entry.png has no readable PNG IHDR chunk');
}

const IEND = Buffer.from('IEND');
if (!data.subarray(data.length - 12).includes(IEND)) {
  problems.push('entry.png does not end with an IEND chunk');
}

if (problems.length > 0) {
  for (const line of problems) console.error(`main.ts: ${line}`);
  process.exit(1);
}

copyFileSync(SRC, join(OUT_DIR, 'entry.png'));
console.error(`main.ts: copied entry.png (${data.length} bytes, ${width}x${height})`);
