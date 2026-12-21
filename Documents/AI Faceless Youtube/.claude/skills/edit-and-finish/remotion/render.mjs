// Renders a batch of jobs with one bundle: node render.mjs JOBS.json
// JOBS.json = {"publicDir": "...", "concurrency": null, "jobs": [{"id", "composition", "props", "out"}]}
// Set REMOTION_BROWSER to a Chrome/Chromium path to skip Remotion's own browser download.
import {bundle} from '@remotion/bundler';
import {renderMedia, selectComposition} from '@remotion/renderer';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const jobsFile = process.argv[2];
if (!jobsFile) {
  console.error('usage: node render.mjs JOBS.json');
  process.exit(2);
}
const spec = JSON.parse(fs.readFileSync(jobsFile, 'utf8'));
const browserExecutable = process.env.REMOTION_BROWSER || null;

const serveUrl = await bundle({entryPoint: path.join(here, 'src', 'index.ts'), publicDir: spec.publicDir || null});
const failed = [];
for (const job of spec.jobs) {
  try {
    const composition = await selectComposition({serveUrl, id: job.composition, inputProps: job.props, browserExecutable});
    fs.mkdirSync(path.dirname(job.out), {recursive: true});
    await renderMedia({
      composition,
      serveUrl,
      codec: 'h264',
      crf: 16,
      muted: true,
      outputLocation: job.out,
      inputProps: job.props,
      browserExecutable,
      concurrency: spec.concurrency ?? null,
      chromiumOptions: {gl: 'swangle'},
      logLevel: 'error',
    });
    console.log(`rendered ${job.id} -> ${job.out}`);
  } catch (e) {
    console.error(`FAILED ${job.id}: ${e?.message || e}`);
    failed.push(job.id);
  }
}
if (failed.length) {
  console.error(`failed: ${failed.join(', ')}`);
  process.exit(1);
}
