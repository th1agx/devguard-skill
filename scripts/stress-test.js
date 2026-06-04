#!/usr/bin/env node

const fs = require("fs");
const path = require("path");
const { performance } = require("perf_hooks");

function arg(name, fallback) {
  const index = process.argv.indexOf(`--${name}`);
  return index >= 0 && process.argv[index + 1] ? process.argv[index + 1] : fallback;
}

function usage() {
  console.log("Usage: node scripts/stress-test.js --url <url> [--total 100] [--concurrency 10] [--timeout 5000] [--output reports/stress-test-report.md]");
}

const url = arg("url");
if (process.argv.includes("--help")) {
  usage();
  process.exit(0);
}
if (!url) {
  usage();
  process.exit(0);
}

const total = Number(arg("total", "100"));
const concurrency = Number(arg("concurrency", "10"));
const timeoutMs = Number(arg("timeout", "5000"));
const output = arg("output", "reports/stress-test-report.md");

async function oneRequest() {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);
  const start = performance.now();
  try {
    const response = await fetch(url, { signal: controller.signal });
    await response.arrayBuffer();
    return { ok: response.ok, status: response.status, ms: performance.now() - start };
  } catch (error) {
    return { ok: false, status: "ERR", ms: performance.now() - start, error: error.message };
  } finally {
    clearTimeout(timer);
  }
}

async function run() {
  let next = 0;
  const results = [];
  async function worker() {
    while (next < total) {
      next += 1;
      results.push(await oneRequest());
    }
  }
  const workers = Array.from({ length: Math.min(concurrency, total) }, worker);
  const started = performance.now();
  await Promise.all(workers);
  const elapsed = performance.now() - started;
  return { results, elapsed };
}

function report(results, elapsed) {
  const latencies = results.map((item) => item.ms);
  const failures = results.filter((item) => !item.ok).length;
  const avg = latencies.reduce((a, b) => a + b, 0) / latencies.length;
  const statuses = {};
  for (const result of results) statuses[result.status] = (statuses[result.status] || 0) + 1;
  return [
    "# Stress Test Report",
    "",
    "## Summary",
    "",
    `- Status: ${failures === 0 ? "passed" : "failed"}`,
    `- Date: ${new Date().toISOString()}`,
    `- URL: ${url}`,
    `- Total requests: ${total}`,
    `- Concurrency: ${concurrency}`,
    `- Timeout: ${timeoutMs} ms`,
    "",
    "## Results",
    "",
    `- Completed: ${results.length}`,
    `- Failed: ${failures}`,
    `- Average latency: ${avg.toFixed(1)} ms`,
    `- Min latency: ${Math.min(...latencies).toFixed(1)} ms`,
    `- Max latency: ${Math.max(...latencies).toFixed(1)} ms`,
    `- Total elapsed: ${elapsed.toFixed(1)} ms`,
    `- HTTP statuses: ${JSON.stringify(statuses)}`,
    "",
    "## Limitations",
    "",
    "This is a basic local HTTP load probe. It does not replace professional performance testing.",
    "",
  ].join("\n");
}

run()
  .then(({ results, elapsed }) => {
    fs.mkdirSync(path.dirname(output), { recursive: true });
    fs.writeFileSync(output, report(results, elapsed));
    console.log(`Wrote ${output}`);
    process.exit(results.every((item) => item.ok) ? 0 : 1);
  })
  .catch((error) => {
    console.error(error);
    process.exit(1);
  });
