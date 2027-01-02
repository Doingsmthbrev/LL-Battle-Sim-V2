#!/usr/bin/env node
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const corpus = JSON.parse(fs.readFileSync(path.join(__dirname, "samples.json"), "utf8"));
function inspect(sample) {
  const s = String(sample.code || "").trim();
  const alphabet = /^[A-Za-z0-9+/_=-]+$/.test(s);
  const standardAlphabet = /^[A-Za-z0-9+/]+={0,2}$/.test(s);
  const remainder = s.replace(/=+$/, "").length % 4;
  let bytes = null, base64Error = null;
  if (standardAlphabet && remainder !== 1) {
    try { bytes = Buffer.from(s, "base64"); }
    catch (e) { base64Error = e.message; }
  } else {
    base64Error = remainder === 1 ? "Base64 payload length remainder is 1 (invalid)" : "Non-standard Base64 alphabet or padding";
  }
  const signatures = [];
  if (bytes) {
    if (bytes.length >= 2 && bytes[0] === 0x1f && bytes[1] === 0x8b) signatures.push("gzip");
    if (bytes.length >= 2 && bytes[0] === 0x78) signatures.push("possible-zlib");
    if (bytes.length >= 4 && bytes.subarray(0,4).toString("hex") === "504b0304") signatures.push("zip");
    if (bytes.length >= 6 && bytes.subarray(0,6).toString("hex") === "fd377a585a00") signatures.push("xz");
  }
  return {label:sample.label,kind:sample.kind,chars:s.length,alphabetValid:alphabet,base64Candidate:!!bytes,decodedBytes:bytes?.length ?? null,base64Error,signatures,source:sample.source};
}
const results = corpus.samples.map(inspect);
const groups = {};
for (const r of results) {
  const key = r.kind + ":" + (r.base64Candidate ? "base64-candidate" : "nonstandard-or-invalid");
  groups[key] = (groups[key] || 0) + 1;
}
console.log(JSON.stringify({sampleCount:results.length,groups,results},null,2));
