// Prints the release notes for the current version, collected from the changelogs of all packages.
import { existsSync, readFileSync } from "node:fs";
import path from "node:path";
import { packages, readJson, root } from "./families.mjs";

const { version } = readJson("packages", "font", "package.json");
const sections = new Map();

for (const dir of Object.keys(packages)) {
  const file = path.join(root, "packages", dir, "CHANGELOG.md");
  if (!existsSync(file)) continue;
  const part = readFileSync(file, "utf8")
    .split(/^## /m)
    .find((p) => p.startsWith(`${version}\n`));
  let title = "Changes";
  for (const line of (part ?? "").split("\n").slice(1)) {
    if (line.startsWith("### ")) title = line.slice(4);
    else if (line.trim() && !line.includes("Updated dependencies")) sections.set(title, (sections.get(title) ?? new Set()).add(line));
  }
}

const notes = [...sections].map(([title, lines]) => `### ${title}\n\n${[...lines].join("\n")}`).join("\n\n");
console.log(notes || `Version ${version}.`);
