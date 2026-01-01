// Dependency-free lint for nodelib.
//
// Every JavaScript file must pass `node --check` and follow a handful of style
// rules. No npm install, so the CI job needs nothing but a Node binary.
import { spawnSync } from 'node:child_process';
import { readdirSync, readFileSync } from 'node:fs';
import { dirname, join, relative } from 'node:path';
import { fileURLToPath } from 'node:url';

const MAX_LINE = 100;
const root = join(dirname(fileURLToPath(import.meta.url)), '..');

function sourceFiles(dir) {
  const found = [];
  for (const entry of readdirSync(dir, { withFileTypes: true })) {
    if (entry.name === 'node_modules' || entry.name.startsWith('.')) continue;
    const path = join(dir, entry.name);
    if (entry.isDirectory()) found.push(...sourceFiles(path));
    else if (/\.(js|mjs)$/.test(entry.name)) found.push(path);
  }
  return found.sort();
}

function check(path) {
  const name = relative(root, path);
  const problems = [];
  const syntax = spawnSync(process.execPath, ['--check', path], { encoding: 'utf8' });
  if (syntax.status !== 0) {
    const detail = (syntax.stderr || '').trim().split('\n').slice(0, 5).join('\n  ');
    problems.push(`${name}: syntax error\n  ${detail}`);
  }
  const source = readFileSync(path, 'utf8');
  if (source.length > 0 && !source.endsWith('\n')) {
    problems.push(`${name}: no newline at end of file`);
  }
  source.split('\n').forEach((line, index) => {
    const where = `${name}:${index + 1}`;
    if (line.includes('\t')) problems.push(`${where}: tab character`);
    if (line !== line.trimEnd()) problems.push(`${where}: trailing whitespace`);
    if (line.length > MAX_LINE) problems.push(`${where}: line longer than ${MAX_LINE} characters`);
  });
  return problems;
}

const files = sourceFiles(root);
const problems = files.flatMap(check);
for (const problem of problems) console.log(problem);
if (problems.length > 0) {
  console.log(`lint failed: ${problems.length} problem(s) in ${files.length} file(s)`);
  process.exit(1);
}
console.log(`lint ok: ${files.length} file(s)`);
