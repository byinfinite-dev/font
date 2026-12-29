// Creates the downloads for a GitHub release: one zip per family and one with everything.
import { execFileSync } from "node:child_process";
import { cpSync, mkdirSync, rmSync } from "node:fs";
import path from "node:path";
import { families, readJson, root } from "./families.mjs";

const { version } = readJson("packages", "font", "package.json");
const out = path.join(root, "release");
rmSync(out, { recursive: true, force: true });
const all = path.join(out, `infinite-fonts-${version}`);

for (const { file } of Object.values(families)) {
  const dir = path.join(all, file);
  mkdirSync(dir, { recursive: true });
  cpSync(path.join(root, "fonts", file), dir, { recursive: true });
  cpSync(path.join(root, "LICENSE.txt"), path.join(dir, "LICENSE.txt"));
  execFileSync("zip", ["-qr", path.join(out, `${file}-${version}.zip`), file], { cwd: all });
}
execFileSync("zip", ["-qr", path.join(out, `infinite-fonts-${version}.zip`), path.basename(all)], { cwd: out });
rmSync(all, { recursive: true, force: true });
console.log(`Release archives for ${version} are in release/`);
