// Installs the packed packages in a fresh Next.js app and builds it, the way a user would.
import { execFileSync } from "node:child_process";
import { mkdirSync, mkdtempSync, readdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import path from "node:path";
import { packages, root } from "./families.mjs";

const next = process.env.NEXT_VERSION ?? "latest";
const dir = mkdtempSync(path.join(tmpdir(), "infinite-fonts-"));
const run = (cmd, args, cwd = dir) =>
  execFileSync(cmd, args, { cwd, stdio: ["ignore", "pipe", "inherit"], encoding: "utf8", env: { ...process.env, NEXT_TELEMETRY_DISABLED: "1" } });
const write = (file, text) => {
  mkdirSync(path.dirname(path.join(dir, file)), { recursive: true });
  writeFileSync(path.join(dir, file), text);
};

try {
  const tarballs = Object.keys(packages).map((p) =>
    path.join(dir, JSON.parse(run("npm", ["pack", "--json", "--pack-destination", dir], path.join(root, "packages", p)))[0].filename),
  );
  write("package.json", JSON.stringify({ name: "integration", private: true, scripts: { build: "next build" } }));
  write(
    "tsconfig.json",
    JSON.stringify({
      compilerOptions: {
        strict: true,
        module: "esnext",
        moduleResolution: "bundler",
        jsx: "preserve",
        lib: ["dom", "esnext"],
        noEmit: true,
        skipLibCheck: true,
        esModuleInterop: true,
      },
      include: ["**/*.ts", "**/*.tsx"],
    }),
  );
  write(
    "app/layout.tsx",
    `import type { ReactNode } from "react";
import { InfiniteSerif, InfiniteMono } from "@byinfinite/font";
import { InfiniteSans } from "@byinfinite/font/sans-with-italic";
import { InfiniteSans as SansOnly } from "@byinfinite/font-sans";
import { InfiniteMonoNonVariable } from "@byinfinite/font-mono/non-variable";
import { InfiniteSerif as SerifOnly } from "@byinfinite/font-serif";
import "@byinfinite/font/css/sans.css";

const fonts = [InfiniteSerif, InfiniteMono, InfiniteSans, SansOnly, InfiniteMonoNonVariable, SerifOnly];

export default function Layout({ children }: { children: ReactNode }) {
  return (
    <html lang="en" className={fonts.map((f) => f.variable).join(" ")}>
      <body className={InfiniteSans.className}>{children}</body>
    </html>
  );
}
`,
  );
  write("app/page.tsx", `export default function Page() {\n  return <h1 style={{ fontFamily: "var(--font-infinite-serif)" }}>Infinite</h1>;\n}\n`);
  run("npm", ["install", "--no-audit", "--no-fund", `next@${next}`, "react@latest", "react-dom@latest", "typescript@5", "@types/react@latest", "@types/node@latest", ...tarballs]);
  run("npm", ["run", "build"]);

  const files = readdirSync(path.join(dir, ".next"), { recursive: true }).map(String);
  const fonts = files.filter((f) => f.endsWith(".woff2"));
  const css = files
    .filter((f) => f.endsWith(".css"))
    .map((f) => readFileSync(path.join(dir, ".next", f), "utf8"))
    .join("\n");
  if (fonts.length < 20) throw new Error(`Expected the build to emit the fonts, found ${fonts.length}`);
  for (const v of ["--font-infinite-sans", "--font-infinite-serif", "--font-infinite-mono"]) if (!css.includes(v)) throw new Error(`${v} is missing from the built CSS`);
  console.log(`Next.js ${next}: build passed, ${fonts.length} font files emitted.`);
} finally {
  rmSync(dir, { recursive: true, force: true });
}
