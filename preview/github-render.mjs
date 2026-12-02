// Refresh the GitHub-generated fragment before running render.py --github.
import { readFileSync, writeFileSync } from 'node:fs';
const response = await fetch('https://api.github.com/markdown/raw', {
  method: 'POST',
  headers: { 'Content-Type': 'text/plain', 'User-Agent': 'engineering-fieldnotes-preview' },
  body: readFileSync('README.md', 'utf8'),
});
if (!response.ok) throw new Error(`GitHub Markdown API returned ${response.status}`);
writeFileSync('preview/github-rendered.html', await response.text());
console.log('Wrote GitHub-rendered HTML fragment.');
