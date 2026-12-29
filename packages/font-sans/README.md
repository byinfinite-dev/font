![Infinite Sans](https://raw.githubusercontent.com/byinfinite-dev/font/main/images/sans.png)

# @byinfinite/font-sans

Infinite Sans is a clean, quiet sans serif for interfaces and websites. Variable from 100 to 900, upright and italic, for 611 languages in Latin, Cyrillic and Greek.

## Installation

```sh
npm install @byinfinite/font-sans
# or
bun add @byinfinite/font-sans
# or
pnpm add @byinfinite/font-sans
# or
yarn add @byinfinite/font-sans
```

## Next.js

```jsx
import { InfiniteSans } from "@byinfinite/font-sans";

export default function RootLayout({ children }) {
  return (
    <html lang="en" className={InfiniteSans.variable}>
      <body className={InfiniteSans.className}>{children}</body>
    </html>
  );
}
```

| Import                               | Export                    | CSS variable                        |
| ------------------------------------ | ------------------------- | ----------------------------------- |
| `@byinfinite/font-sans`              | `InfiniteSans`            | `--font-infinite-sans`              |
| `@byinfinite/font-sans/with-italic`  | `InfiniteSans`            | `--font-infinite-sans`              |
| `@byinfinite/font-sans/non-variable` | `InfiniteSansNonVariable` | `--font-infinite-sans-non-variable` |

On Next.js 14 or older, add `"@byinfinite/font-sans"` to `transpilePackages` in your Next.js config.

## Tailwind CSS 4

```css
@theme inline {
  --font-sans: var(--font-infinite-sans);
}
```

## Any other project

```js
import "@byinfinite/font-sans/css";
```

```css
body {
  font-family: var(--font-infinite-sans);
  font-weight: 450; /* any value from 100 to 900 */
}
```

The stylesheet splits the font by script, so visitors download only what a page needs. Single files are available under `@byinfinite/font-sans/fonts/infinite-sans/`, as WOFF2 and TTF.

Looking for all three families? Use [`@byinfinite/font`](https://www.npmjs.com/package/@byinfinite/font). The full documentation is on [GitHub](https://github.com/byinfinite-dev/font).

## License

[SIL Open Font License 1.1](https://github.com/byinfinite-dev/font/blob/main/LICENSE.txt)
