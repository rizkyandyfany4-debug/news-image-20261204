import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = new URL("./entry.png", import.meta.url).pathname;

const data = readFileSync(src);
if (data.length > 1024 * 1024) {
  throw new Error("entry.png exceeds 1 MiB");
}
if (data[0] !== 0x89 || data[1] !== 0x50 || data[2] !== 0x4e || data[3] !== 0x47) {
  throw new Error("entry.png is not a PNG");
}
const width = data.readUInt32BE(16);
const height = data.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  throw new Error("entry.png exceeds 1024x1024");
}

mkdirSync(outDir, { recursive: true });
const dest = join(outDir, "entry.png");
copyFileSync(src, dest);
console.log(`Wrote ${dest} (${width}x${height}, ${data.length} bytes)`);
