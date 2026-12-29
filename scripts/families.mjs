// Shared description of the families and packages. Everything else is generated from this.
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import path from "node:path";

export const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");

export const weights = [
  ["Thin", 100],
  ["ExtraLight", 200],
  ["Light", 300],
  ["Regular", 400],
  ["Medium", 500],
  ["SemiBold", 600],
  ["Bold", 700],
  ["ExtraBold", 800],
  ["Black", 900],
];

const mono = ["ui-monospace", "SFMono-Regular", "Roboto Mono", "Menlo", "Monaco", "Liberation Mono", "DejaVu Sans Mono", "Courier New", "monospace"];

export const families = {
  sans: { key: "sans", file: "InfiniteSans", name: "Infinite Sans", italic: true, fallback: ["ui-sans-serif", "system-ui", "sans-serif"] },
  serif: { key: "serif", file: "InfiniteSerif", name: "Infinite Serif", italic: false, fallback: ["ui-serif", "Georgia", "serif"] },
  mono: { key: "mono", file: "InfiniteMono", name: "Infinite Mono", italic: true, fallback: mono, adjustFontFallback: false },
};

export const packages = {
  font: ["sans", "serif", "mono"],
  "font-sans": ["sans"],
  "font-serif": ["serif"],
  "font-mono": ["mono"],
};

/** File name part of a style: Regular + italic becomes "Italic", Bold + italic becomes "BoldItalic". */
export const styleName = (weight, italic) => (italic ? (weight === "Regular" ? "Italic" : `${weight}Italic`) : weight);

export const readJson = (...parts) => JSON.parse(readFileSync(path.join(root, ...parts), "utf8"));
