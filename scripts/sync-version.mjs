// Keeps the version inside the font files in step with the npm packages.
// npm 1.2.3 becomes font version 1.203: fonts only have two parts, so the patch number takes two digits.
import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import path from "node:path";
import { packages, readJson, root } from "./families.mjs";

const versions = new Set(Object.keys(packages).map((p) => readJson("packages", p, "package.json").version));
if (versions.size !== 1) {
  console.error(`The packages must share one version, found: ${[...versions].join(", ")}`);
  process.exit(1);
}
const [major, minor, patch] = [...versions][0].split("-")[0].split(".").map(Number);
if (minor > 9 || patch > 99) {
  console.error("Font versions allow minor 0 to 9 and patch 0 to 99. Use a major release instead.");
  process.exit(1);
}
const wanted = `${major}.${minor}${String(patch).padStart(2, "0")}`;
const file = path.join(root, "sources", "VERSION");
const current = readFileSync(file, "utf8").trim();
if (process.argv.includes("--check")) {
  if (current !== wanted) {
    console.error(`sources/VERSION is ${current}, expected ${wanted}. Run "node scripts/sync-version.mjs" and rebuild the fonts.`);
    process.exit(1);
  }
  console.log(`Versions match: ${wanted}`);
} else if (current !== wanted) {
  writeFileSync(file, `${wanted}\n`);
  // The UFO sources carry the version too.
  const [fontMajor, fontMinor] = wanted.split(".").map(Number);
  const sources = path.join(root, "sources");
  const folders = readdirSync(sources, { withFileTypes: true }).filter((d) => d.isDirectory());
  for (const { name } of folders) {
    for (const ufo of readdirSync(path.join(sources, name)).filter((f) => f.endsWith(".ufo"))) {
      const info = path.join(sources, name, ufo, "fontinfo.plist");
      const text = readFileSync(info, "utf8")
        .replace(/(<key>versionMajor<\/key>\s*<integer>)\d+/, (_, start) => start + fontMajor)
        .replace(/(<key>versionMinor<\/key>\s*<integer>)\d+/, (_, start) => start + fontMinor);
      writeFileSync(info, text);
    }
  }
  console.log(`sources/VERSION: ${current} to ${wanted}`);
}
