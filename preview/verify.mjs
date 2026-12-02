import { readFileSync, existsSync } from 'node:fs';
const source = readFileSync('README.md', 'utf8');
const urls = [...new Set([...source.matchAll(/https:\/\/[^)"\s>]+/g)].map((match) => match[0]))];
const assets = [...new Set([...source.matchAll(/(?:src|srcset)="(assets\/[^" ]+)"/g)].map((match) => match[1]))];
let failures = 0;
let blocked = 0;
for (const asset of assets) {
  const exists = existsSync(asset);
  console.log(`${exists ? 'OK' : 'MISSING'} ${asset}`);
  if (!exists) failures++;
}
for (let start = 0; start < urls.length; start += 4) {
  const results = await Promise.all(urls.slice(start, start + 4).map(async (url) => {
    try {
      let response = await fetch(url, { method: 'HEAD', redirect: 'follow' });
      if (response.status === 405) response = await fetch(url, { redirect: 'follow' });
      return { url, status: response.status };
    } catch (error) { return { url, status: error.message }; }
  }));
  for (const { url, status } of results) {
    console.log(`${status} ${url}`);
    if ((status === 999 && url.includes('linkedin.com/')) || (status === 403 && url.includes('npmjs.com/'))) blocked++;
    else if (typeof status !== 'number' || status >= 400) failures++;
  }
}
console.log(`${assets.length} assets · ${urls.length} unique URLs · ${failures} failures · ${blocked} anti-bot responses (not HTTP-verified)`);
if (failures) process.exitCode = 1;
