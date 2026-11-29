// Entry program for make.fun news-image-20261129.
//
// The image is rendered ahead of time by render.py and shipped in this
// repository as entry.png. This program only validates it against the
// competition's gate (PNG, at most 1 MiB, at most 1024x1024) and copies
// it, byte for byte, to the output directory, so both graded runs
// produce identical bytes. It reads no network and no environment
// value other than MAKEFUN_OUTPUT_DIR, so its output is deterministic.
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;

function readPngSize(bytes: Buffer): { width: number; height: number } {
  if (bytes.length < 24) throw new Error("entry.png is too short to be a PNG");
  for (let i = 0; i < PNG_MAGIC.length; i++) {
    if (bytes[i] !== PNG_MAGIC[i]) throw new Error("entry.png is not a PNG");
  }
  if (bytes.toString("ascii", 12, 16) !== "IHDR") {
    throw new Error("entry.png has no IHDR chunk");
  }
  return { width: bytes.readUInt32BE(16), height: bytes.readUInt32BE(20) };
}

function main(): void {
  const here = dirname(fileURLToPath(import.meta.url));
  const source = join(here, "entry.png");
  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
  const bytes = readFileSync(source);
  if (bytes.length > MAX_BYTES) {
    throw new Error(`entry.png is ${bytes.length} bytes (max ${MAX_BYTES})`);
  }
  const { width, height } = readPngSize(bytes);
  if (width > MAX_SIDE || height > MAX_SIDE) {
    throw new Error(`entry.png is ${width}x${height} (max ${MAX_SIDE}x${MAX_SIDE})`);
  }
  mkdirSync(outDir, { recursive: true });
  const target = join(outDir, "entry.png");
  writeFileSync(target, bytes);
  console.log(`wrote ${target} (${bytes.length} bytes, ${width}x${height})`);
}

main();
