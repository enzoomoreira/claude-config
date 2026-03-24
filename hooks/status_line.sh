#!/usr/bin/env bash
input=$(cat)
echo "$input" | node -e "
const chunks = [];
process.stdin.on('data', c => chunks.push(c));
process.stdin.on('end', () => {
  const d = JSON.parse(chunks.join(''));
  const model = (d.model?.display_name || 'unknown').replace(/Claude ([0-9.]+) /, '\$1 ').replace(/Claude /, '');
  const size = d.context_window?.context_window_size || 0;
  const u = d.context_window?.current_usage || {};
  const current = (u.input_tokens || 0) + (u.cache_creation_input_tokens || 0) + (u.cache_read_input_tokens || 0);
  const pct = size > 0 ? Math.floor(current * 100 / size) : 0;
  const filled = Math.floor(pct / 10);
  const bar = '='.repeat(filled) + ' '.repeat(10 - filled);
  const currentK = Math.floor(current / 1000);
  const sizeK = Math.floor(size / 1000);
  const cwd = d.workspace?.current_dir || '.';
  const project = cwd.replace(/\\\\/g, '/').split('/').pop();

  let gitBranch = '';
  try {
    gitBranch = require('child_process').execSync('git --no-optional-locks branch --show-current', { cwd, stdio: ['pipe','pipe','pipe'] }).toString().trim();
  } catch {}

  const m = '\\x1b[35m';
  const c = '\\x1b[36m';
  const y = '\\x1b[33m';
  const g = '\\x1b[32m';
  const b = '\\x1b[34m';
  const r = '\\x1b[0m';

  let line = m + model + r + ' ' + c + '[' + bar + ']' + r + ' ' + y + pct + '%' + r + ' | ' + m + currentK + 'k/' + sizeK + 'k' + r;
  if (gitBranch) line += ' | ' + g + gitBranch + r;
  line += ' | ' + b + project + r;
  process.stdout.write(line + '\\n');
});
"
