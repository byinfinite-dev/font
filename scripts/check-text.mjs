// House style for text files: plain hyphens and commas instead of long dashes, no trailing spaces, no leftover placeholders.
import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";
import path from "node:path";
import { root } from "./families.mjs";

const files = execFileSync("git", ["ls-files", "--cached", "--others", "--exclude-standard", "--", ".", ":!sources/Infinite*", ":!fonts"], { cwd: root, encoding: "utf8" })
  .split("\n")
  .filter((f) => /\.(md|mjs|js|json|ya?ml|py|txt)$|^\.github\/CODEOWNERS$/.test(f))
  .filter((f) => !/package-lock\.json$|(^|\/)(OFL|LICENSE)\.txt$/.test(f));

const rules = [
  [/[\u2013\u2014]/u, "use a comma, colon or plain hyphen instead of a long dash"],
  [/[ \t]+$/, "trailing whitespace"],
  [/lorem ipsum|TODO:|FIXME:|\[INSERT/i, "leftover placeholder"],
];

let problems = 0;
for (const file of files) {
  readFileSync(path.join(root, file), "utf8")
    .split("\n")
    .forEach((line, i) => {
      if (file === "scripts/check-text.mjs") return;
      for (const [pattern, message] of rules) {
        if (pattern.test(line)) {
          problems++;
          console.error(`${file}:${i + 1} ${message}`);
        }
      }
    });
}
if (problems) process.exit(1);
console.log(`Checked ${files.length} text files.`);
