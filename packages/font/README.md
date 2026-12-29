![Infinite Sans, Infinite Serif and Infinite Mono](https://raw.githubusercontent.com/byinfinite-dev/font/main/images/hero-light.png)

# @byinfinite/font

Infinite Sans, Infinite Serif and Infinite Mono in one package. Variable from 100 to 900, for 611 languages in Latin, Cyrillic and Greek.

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

## Next.js

```jsx
import { InfiniteSans } from "@byinfinite/font/sans";
import { InfiniteSerif } from "@byinfinite/font/serif";
import { InfiniteMono } from "@byinfinite/font/mono";

const fonts = [InfiniteSans, InfiniteSerif, InfiniteMono].map((f) => f.variable).join(" ");

export default function RootLayout({ children }) {
  return (
    <html lang="en" className={fonts}>
      <body className={InfiniteSans.className}>{children}</body>
    </html>
  );
}
```

Import from the family entry points as shown. The main entry point, `@byinfinite/font`, loads all three families.

| Import                                                                            | CSS variable                         |
| --------------------------------------------------------------------------------- | ------------------------------------ |
| `@byinfinite/font/sans`, `/sans-with-italic`                                      | `--font-infinite-sans`               |
| `@byinfinite/font/serif`                                                          | `--font-infinite-serif`              |
| `@byinfinite/font/mono`, `/mono-with-italic`                                      | `--font-infinite-mono`               |
| `@byinfinite/font/sans-non-variable`, `/serif-non-variable`, `/mono-non-variable` | the names above plus `-non-variable` |

On Next.js 14 or older, add `"@byinfinite/font"` to `transpilePackages` in your Next.js config.

## Any other project

```js
import "@byinfinite/font/css"; // all three families
import "@byinfinite/font/css/mono.css"; // or one of them
```

```css
body {
  font-family: var(--font-infinite-sans);
}
```

This package contains WOFF2 files. For TTF files, use `@byinfinite/font-sans`, `@byinfinite/font-serif` or `@byinfinite/font-mono`.

The full documentation is on [GitHub](https://github.com/byinfinite-dev/font).

## License

[SIL Open Font License 1.1](https://github.com/byinfinite-dev/font/blob/main/LICENSE.txt)
