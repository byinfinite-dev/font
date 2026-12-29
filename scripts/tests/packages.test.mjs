import assert from "node:assert/strict";
import { existsSync, readFileSync, statSync } from "node:fs";
import path from "node:path";
import { test } from "node:test";
import { families, packages, readJson, root } from "../families.mjs";

for (const [dir, keys] of Object.entries(packages)) {
  const base = path.join(root, "packages", dir);
  const pkg = readJson("packages", dir, "package.json");

  test(`${pkg.name}: metadata is ready for publishing`, () => {
    assert.equal(pkg.name, `@byinfinite/${dir}`);
    assert.equal(pkg.license, "OFL-1.1");
    assert.equal(pkg.publishConfig.access, "public");
    assert.equal(pkg.repository.url, "git+https://github.com/byinfinite-dev/font.git");
    assert.equal(pkg.repository.directory, `packages/${dir}`);
    assert.equal(pkg.version, readJson("packages", "font", "package.json").version);
    for (const f of ["README.md", "LICENSE.txt"]) assert.ok(existsSync(path.join(base, f)), `${f} is missing`);
  });

  test(`${pkg.name}: every export points to a file`, () => {
    for (const [name, target] of Object.entries(pkg.exports)) {
      const files = typeof target === "string" ? [target] : Object.values(target);
      for (const f of files.filter((f) => !f.includes("*"))) assert.ok(existsSync(path.join(base, f)), `${name}: ${f} is missing`);
    }
  });

  for (const key of keys) {
    const { file, italic, name } = families[key];
    const entries = [`${key}.js`, `${key}-non-variable.js`, ...(italic ? [`${key}-with-italic.js`] : [])];

    test(`${pkg.name}: ${name} entry points reference real fonts`, () => {
      for (const entry of entries) {
        const code = readFileSync(path.join(base, "dist", entry), "utf8");
        const paths = [...code.matchAll(/"(\.\/fonts\/[^"]+)"/g)].map((m) => m[1]);
        assert.ok(paths.length > 0, `${entry} has no fonts`);
        for (const p of paths) assert.ok(statSync(path.join(base, "dist", p)).size > 10_000, `${p} is too small`);
        assert.match(code, new RegExp(`export const ${file}`));
        assert.ok(existsSync(path.join(base, "dist", entry.replace(".js", ".d.ts"))), `${entry} has no types`);
      }
    });

    test(`${pkg.name}: ${name} stylesheets reference real fonts`, () => {
      for (const sheet of [`${key}.css`, `${key}-non-variable.css`]) {
        const css = readFileSync(path.join(base, "dist", "css", sheet), "utf8");
        const urls = [...css.matchAll(/url\("([^"]+)"\)/g)].map((m) => m[1]);
        assert.ok(urls.length >= 7, `${sheet} has too few fonts`);
        for (const u of urls) assert.ok(existsSync(path.join(base, "dist", "css", u)), `${u} is missing`);
        assert.ok(css.includes(`--font-infinite-${key}:`), `${sheet} has no CSS variable`);
      }
    });
  }
}
