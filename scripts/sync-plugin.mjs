import { promises as fs } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const bundle = path.join(root, 'plugins/stoners-design');
for (const name of ['skills', 'mcp', '.codex-plugin']) {
  await fs.cp(path.join(root, name), path.join(bundle, name), { recursive: true, force: true });
}
await fs.mkdir(path.join(bundle, '.claude-plugin'), { recursive: true });
for (const name of ['.claude-plugin/plugin.json', 'plugin.json', '.mcp.json', 'skill-catalog.json']) {
  await fs.copyFile(path.join(root, name), path.join(bundle, name));
}
console.log('Synchronized the marketplace plugin with the root collection.');
