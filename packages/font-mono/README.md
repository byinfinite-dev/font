![Infinite Mono](https://raw.githubusercontent.com/byinfinite-dev/font/main/images/mono.png)

# @byinfinite/font-mono

Infinite Mono is made for code, terminals and tables. Every character has the same width. Variable from 100 to 900, upright and italic, with box drawing characters.

## Installation

```sh
npm install @byinfinite/font-mono
# or
bun add @byinfinite/font-mono
# or
pnpm add @byinfinite/font-mono
# or
yarn add @byinfinite/font-mono
```

## Next.js

```jsx
import { InfiniteMono } from "@byinfinite/font-mono";

export default function RootLayout({ children }) {
  return (
    <html lang="en" className={InfiniteMono.variable}>
      <body className={InfiniteMono.className}>{children}</body>
    </html>
  );
}
```

| Import                               | Export                    | CSS variable                        |
| ------------------------------------ | ------------------------- | ----------------------------------- |
| `@byinfinite/font-mono`              | `InfiniteMono`            | `--font-infinite-mono`              |
| `@byinfinite/font-mono/with-italic`  | `InfiniteMono`            | `--font-infinite-mono`              |
| `@byinfinite/font-mono/non-variable` | `InfiniteMonoNonVariable` | `--font-infinite-mono-non-variable` |

On Next.js 14 or older, add `"@byinfinite/font-mono"` to `transpilePackages` in your Next.js config.

## Tailwind CSS 4

```css
@theme inline {
  --font-mono: var(--font-infinite-mono);
}
```

## Any other project

```js
import "@byinfinite/font-mono/css";
```

```css
code {
  font-family: var(--font-infinite-mono);
  font-weight: 450; /* any value from 100 to 900 */
}
```

The stylesheet splits the font by script, so visitors download only what a page needs. Single files are available under `@byinfinite/font-mono/fonts/infinite-mono/`, as WOFF2 and TTF.

Looking for all three families? Use [`@byinfinite/font`](https://www.npmjs.com/package/@byinfinite/font). The full documentation is on [GitHub](https://github.com/byinfinite-dev/font).

## License

[SIL Open Font License 1.1](https://github.com/byinfinite-dev/font/blob/main/LICENSE.txt)
