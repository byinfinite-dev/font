![Infinite Serif](https://raw.githubusercontent.com/byinfinite-dev/font/main/images/serif.png)

# @byinfinite/font-serif

Infinite Serif has fine serifs and strong contrast, for headlines and longer reading. Variable from 100 to 900, for 611 languages in Latin, Cyrillic and Greek.

## Installation

```sh
npm install @byinfinite/font-serif
# or
bun add @byinfinite/font-serif
# or
pnpm add @byinfinite/font-serif
# or
yarn add @byinfinite/font-serif
```

## Next.js

```jsx
import { InfiniteSerif } from "@byinfinite/font-serif";

export default function RootLayout({ children }) {
  return (
    <html lang="en" className={InfiniteSerif.variable}>
      <body className={InfiniteSerif.className}>{children}</body>
    </html>
  );
}
```

| Import                                | Export                     | CSS variable                         |
| ------------------------------------- | -------------------------- | ------------------------------------ |
| `@byinfinite/font-serif`              | `InfiniteSerif`            | `--font-infinite-serif`              |
| `@byinfinite/font-serif/non-variable` | `InfiniteSerifNonVariable` | `--font-infinite-serif-non-variable` |

On Next.js 14 or older, add `"@byinfinite/font-serif"` to `transpilePackages` in your Next.js config.

## Tailwind CSS 4

```css
@theme inline {
  --font-serif: var(--font-infinite-serif);
}
```

## Any other project

```js
import "@byinfinite/font-serif/css";
```

```css
h1 {
  font-family: var(--font-infinite-serif);
  font-weight: 450; /* any value from 100 to 900 */
}
```

The stylesheet splits the font by script, so visitors download only what a page needs. Single files are available under `@byinfinite/font-serif/fonts/infinite-serif/`, as WOFF2 and TTF.

Looking for all three families? Use [`@byinfinite/font`](https://www.npmjs.com/package/@byinfinite/font). The full documentation is on [GitHub](https://github.com/byinfinite-dev/font).

## License

[SIL Open Font License 1.1](https://github.com/byinfinite-dev/font/blob/main/LICENSE.txt)
