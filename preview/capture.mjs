// Capture at true CSS viewport widths using Chromium's DevTools protocol.
import { spawn } from 'node:child_process';
import { writeFileSync, mkdirSync, mkdtempSync, rmSync } from 'node:fs';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { tmpdir } from 'node:os';

const chrome = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const port = 19929;
const root = resolve('preview');
const output = resolve(root, 'screenshots');
mkdirSync(output, { recursive: true });
const tempRoot = resolve(process.env.LOCALAPPDATA ?? tmpdir(), 'Temp', 'opencode');
mkdirSync(tempRoot, { recursive: true });
const profile = mkdtempSync(resolve(tempRoot, 'fieldnotes-chrome-'));
const processChrome = spawn(chrome, [
  '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars',
  `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`,
  'about:blank',
], { stdio: 'ignore' });

const delay = (ms) => new Promise((done) => setTimeout(done, ms));
let ws;
let nextId = 0;
const pending = new Map();
const call = (method, params = {}) => new Promise((ok, fail) => {
  const id = ++nextId;
  pending.set(id, { ok, fail });
  ws.send(JSON.stringify({ id, method, params }));
});

try {
  let target;
  for (let attempt = 0; attempt < 60; attempt++) {
    try {
      const targets = await (await fetch(`http://localhost:${port}/json`)).json();
      target = targets.find((item) => item.type === 'page');
      if (target) break;
    } catch { /* Chromium is still starting. */ }
    await delay(100);
  }
  if (!target) throw new Error('Chromium DevTools endpoint did not start');
  ws = new WebSocket(target.webSocketDebuggerUrl);
  await new Promise((ok, fail) => { ws.onopen = ok; ws.onerror = fail; });
  ws.onmessage = ({ data }) => {
    const message = JSON.parse(data);
    const handler = pending.get(message.id);
    if (!handler) return;
    pending.delete(message.id);
    if (message.error) handler.fail(new Error(message.error.message));
    else handler.ok(message.result);
  };

  for (const theme of ['light', 'dark']) {
    for (const [size, width] of [['desktop', 1200], ['mobile', 390]]) {
      await call('Emulation.setDeviceMetricsOverride', { width, height: 900, deviceScaleFactor: 1, mobile: size === 'mobile' });
      await call('Page.navigate', { url: pathToFileURL(resolve(root, `final-${theme}.html`)).href });
      await call('Runtime.evaluate', { expression: 'new Promise(resolve => { if (document.readyState === "complete") resolve(); else addEventListener("load", resolve, {once:true}); })', awaitPromise: true });
      await call('Runtime.evaluate', { expression: 'Promise.all(Array.from(document.images, image => image.decode().catch(() => {})))', awaitPromise: true });
      const { result } = await call('Runtime.evaluate', { expression: '({width: document.documentElement.scrollWidth, height: document.documentElement.scrollHeight})', returnByValue: true });
      const dimensions = result.value;
      const image = await call('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: 0, y: 0, width, height: dimensions.height, scale: 1 } });
      const path = resolve(output, `final-${theme}-${size}.png`);
      writeFileSync(path, Buffer.from(image.data, 'base64'));
      console.log(`${path}: viewport ${width}px, document ${dimensions.width}×${dimensions.height}px`);
    }
  }
} finally {
  ws?.close();
  if (processChrome.exitCode === null) {
    processChrome.kill();
    processChrome.once('exit', () => rmSync(profile, { recursive: true, force: true }));
  } else {
    rmSync(profile, { recursive: true, force: true });
  }
}
