const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { createRequire } = require("node:module");

function packageVersion(entry, name) {
  let folder = path.dirname(entry);
  while (folder !== path.dirname(folder)) {
    const file = path.join(folder, "package.json");
    if (fs.existsSync(file)) {
      const metadata = JSON.parse(fs.readFileSync(file, "utf8"));
      if (metadata.name === name) return metadata.version;
    }
    folder = path.dirname(folder);
  }
  throw new Error("Missing package metadata for " + name);
}

const estree = createRequire(require.resolve("@typescript-eslint/typescript-estree"));
const matcher = packageVersion(estree.resolve("minimatch"), "minimatch");
const next = packageVersion(require.resolve("next"), "next");
const chain = packageVersion(require.resolve("typescript-eslint"), "typescript-eslint");
assert.equal(matcher, "11.0.11");
assert.equal(next, "16.4.5");
assert.equal(chain, "8.75.0");
console.log("GRAPH Next", next, "typescript-eslint", chain, "minimatch", matcher);
