<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="images/hero-dark.png">
    <img alt="Infinite Sans, Infinite Serif and Infinite Mono" src="images/hero-light.png">
  </picture>
</p>

<p align="center">
<a href="https://www.npmjs.com/package/@byinfinite/font"><img alt="npm version" src="https://img.shields.io/npm/v/@byinfinite/font?style=for-the-badge&label=npm&labelColor=000&color=1740ff"></a>
<a href="https://github.com/byinfinite-dev/font/actions/workflows/ci.yml"><img alt="CI status" src="https://img.shields.io/github/actions/workflow/status/byinfinite-dev/font/ci.yml?branch=main&style=for-the-badge&label=CI&labelColor=000&logo=github"></a>
<a href="OFL.txt"><img alt="License: OFL 1.1" src="https://img.shields.io/badge/license-OFL--1.1-1740ff?style=for-the-badge&labelColor=000"></a>
</p>

Infinite is an open source type family by [byInfinite](https://github.com/byinfinite-dev). It has a sans for interfaces, a serif for headlines and a mono for code. All three share the same proportions and weights, so they mix without extra work.

| Family         | Styles                        | Glyphs | Best for                     |
| -------------- | ----------------------------- | ------ | ---------------------------- |
| Infinite Sans  | 9 weights, upright and italic | 1,405  | Interfaces, websites, text   |
| Infinite Serif | 9 weights, upright            | 1,403  | Headlines and longer reading |
| Infinite Mono  | 9 weights, upright and italic | 1,554  | Code, terminals and data     |

Every family covers 611 languages: 537 written in Latin, 72 in Cyrillic and 2 in Greek, counted with the [Hyperglot](https://hyperglot.rosettatype.com) database.

## Installation

```sh
npm install @byinfinite/font
# or
bun add @byinfinite/font
# or
pnpm add @byinfinite/font
# or
yarn add @byinfinite/font
```

Need only one family? Install the smaller package instead.

| Package                                         | Contents                                     |
| ----------------------------------------------- | -------------------------------------------- |
| [`@byinfinite/font`](packages/font)             | Infinite Sans, Infinite Serif, Infinite Mono |
| [`@byinfinite/font-sans`](packages/font-sans)   | Infinite Sans                                |
| [`@byinfinite/font-serif`](packages/font-serif) | Infinite Serif                               |
| [`@byinfinite/font-mono`](packages/font-mono)   | Infinite Mono                                |

To install the fonts on a computer, download a zip from the [latest release](https://github.com/byinfinite-dev/font/releases/latest). Use the files in `ttf`, or the ones in `variable` if your apps support variable fonts. Do not install both.

## Usage

### Next.js

The packages work with [`next/font`](https://nextjs.org/docs/app/getting-started/fonts), so the fonts are hosted with your site and load without layout shift.

```jsx
// app/layout.jsx
import { InfiniteSans } from "@byinfinite/font/sans";
import { InfiniteMono } from "@byinfinite/font/mono";

export default function RootLayout({ children }) {
  return (
    <html lang="en" className={`${InfiniteSans.variable} ${InfiniteMono.variable}`}>
      <body className={InfiniteSans.className}>{children}</body>
    </html>
  );
}
```

| Import                                | Export                     | CSS variable                         |
| ------------------------------------- | -------------------------- | ------------------------------------ |
| `@byinfinite/font/sans`               | `InfiniteSans`             | `--font-infinite-sans`               |
| `@byinfinite/font/sans-with-italic`   | `InfiniteSans`             | `--font-infinite-sans`               |
| `@byinfinite/font/sans-non-variable`  | `InfiniteSansNonVariable`  | `--font-infinite-sans-non-variable`  |
| `@byinfinite/font/serif`              | `InfiniteSerif`            | `--font-infinite-serif`              |
| `@byinfinite/font/serif-non-variable` | `InfiniteSerifNonVariable` | `--font-infinite-serif-non-variable` |
| `@byinfinite/font/mono`               | `InfiniteMono`             | `--font-infinite-mono`               |
| `@byinfinite/font/mono-with-italic`   | `InfiniteMono`             | `--font-infinite-mono`               |
| `@byinfinite/font/mono-non-variable`  | `InfiniteMonoNonVariable`  | `--font-infinite-mono-non-variable`  |

`next/font` preloads every file an entry point uses. The default entry points therefore contain the upright font only. Pick `with-italic` if you set text in italics.

On Next.js 14 or older, add the package to `transpilePackages`:

```js
// next.config.mjs
export default { transpilePackages: ["@byinfinite/font"] };
```

### Tailwind CSS

```css
/* Tailwind CSS 4 */
@theme inline {
  --font-sans: var(--font-infinite-sans);
  --font-serif: var(--font-infinite-serif);
  --font-mono: var(--font-infinite-mono);
}
```

```js
// Tailwind CSS 3, tailwind.config.js
module.exports = {
  theme: {
    extend: {
      fontFamily: {
        sans: ["var(--font-infinite-sans)"],
        serif: ["var(--font-infinite-serif)"],
        mono: ["var(--font-infinite-mono)"],
      },
    },
  },
};
```

### Vite, Astro, SvelteKit and other bundlers

Import the stylesheet once. The fonts are split by script, so an English page downloads about 43 KB.

```js
import "@byinfinite/font/css"; // all three
import "@byinfinite/font/css/sans.css"; // or one of them
```

```css
body {
  font-family: var(--font-infinite-sans);
}
h1 {
  font-family: var(--font-infinite-serif);
  font-weight: 550; /* any value from 100 to 900 */
}
```

### Without a build step

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@byinfinite/font-sans@1/dist/css/sans.css" />
```

### Font files

Every file can be imported by path, for example `@byinfinite/font-sans/fonts/infinite-sans/InfiniteSans-Bold.ttf`. The TTF files are part of the single family packages only.

## The families

### Infinite Sans

![Large letters set in Infinite Sans](images/sans.png)

### Infinite Serif

![A headline and a paragraph set in Infinite Serif](images/serif.png)

### Infinite Mono

![Source code and a table set in Infinite Mono](images/mono.png)

### Weights

![The nine weights of all three families](images/weights.png)

### Languages

![Greetings in many languages](images/languages.png)

### Symbols

Currency signs, arrows, mathematics, keyboard keys and circled numbers are part of every family. Infinite Mono adds box drawing and block characters for terminals.

![A selection of symbols](images/symbols.png)

## OpenType features

| Feature              | CSS                                        | Sans | Serif | Mono    |
| -------------------- | ------------------------------------------ | ---- | ----- | ------- |
| Equal width numbers  | `font-variant-numeric: tabular-nums`       | yes  | yes   | always  |
| Slashed zero         | `font-variant-numeric: slashed-zero`       | yes  | yes   | default |
| Fractions            | `font-variant-numeric: diagonal-fractions` | yes  | yes   | yes     |
| Superscript          | `font-variant-position: super`             | yes  | yes   | yes     |
| Subscript            | `font-variant-position: sub`               | yes  | yes   | yes     |
| Single-storey a      | `font-feature-settings: "ss01"`            | yes  | yes   | yes     |
| Clear I, l and 0     | `font-feature-settings: "ss02"`            | yes  |       |         |
| Zero without a slash | `font-feature-settings: "ss02"`            |      |       | yes     |

## Building from source

You need Python 3.11 or newer and Node.js 22 or newer.

```sh
pip install -r requirements.txt
npm install
npm run build:fonts   # UFO sources to fonts, takes a few minutes
npm run build         # fonts to npm packages
npm test
```

| Folder          | Contents                                        |
| --------------- | ----------------------------------------------- |
| `sources`       | The design: UFO sources with one file per glyph |
| `fonts`         | Compiled variable, static and web fonts         |
| `packages`      | The npm packages                                |
| `scripts`       | Build, check and release tools                  |
| `documentation` | Images and guides                               |

## Contributing

Bug reports, language reviews and pull requests are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md) and the [code of conduct](CODE_OF_CONDUCT.md).

## License

The fonts and all sources are available under the [SIL Open Font License 1.1](LICENSE.txt). You can use them in personal and commercial work, change them and share them. You cannot sell the fonts on their own.
