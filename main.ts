import { copyFileSync, existsSync, mkdirSync, statSync } from 'node:fs';
import { join } from 'node:path';

// The renderer is build-time documentation. Runtime only copies the stored PNG.
const source = new URL('./entry.png', import.meta.url);
if (!existsSync(source)) {
  throw new Error('Missing entry.png beside main.ts');
}
if (statSync(source).size > 1024 * 1024) {
  throw new Error('entry.png exceeds the 1 MiB limit');
}
const destination = process.env.MAKEFUN_OUTPUT_DIR || '/output';
mkdirSync(destination, { recursive: true });
copyFileSync(source, join(destination, 'entry.png'));
