# Contributing

Thank you for helping. You do not need to be a type designer: a clear screenshot of a problem or a review of your own language is just as useful as code.

By taking part you agree to follow the [code of conduct](CODE_OF_CONDUCT.md).

## Ways to help

- **Report a problem.** Use the bug report form and add an image.
- **Review a language.** If you read Vietnamese, Kazakh, Yoruba, Greek or any other supported language, tell us what looks wrong or unusual.
- **Request characters.** Use the character request form.
- **Send a pull request.** For anything larger than a small fix, open an issue first so we can agree on the direction.

## Set up the project

You need Python 3.11 or newer, Node.js 22 or newer and Git.

```sh
git clone https://github.com/byinfinite-dev/font.git
cd font
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
npm install
```

## How the fonts are made

The design lives in `sources`, in the open [UFO](https://unifiedfontobject.org) format. Each family has its own folder:

```text
sources/InfiniteSans/
  InfiniteSans.designspace          how the upright weights belong together
  InfiniteSans-Italic.designspace   the same for the italics
  InfiniteSans-Thin.ufo/
    glyphs/                         one .glif file per glyph
    features.fea                    OpenType features
    kerning.plist, groups.plist     kerning
    fontinfo.plist                  names and metrics
  InfiniteSans-Regular.ufo/
  InfiniteSans-Bold.ufo/
  InfiniteSans-Black.ufo/
```

Only Thin, Regular, Bold and Black are drawn. The build calculates every other weight from them.

You can open the files with any font editor that supports UFO, for example [Fontra](https://fontra.xyz) (free), RoboFont, Glyphs or FontLab. For Fontra, open the `.designspace` file to see all weights at once.

### Change a glyph

1. Edit the glyph in all four weights. If the italic needs the same change, edit it there too.
2. Keep the number, order and type of points the same in every weight. Otherwise the weights cannot be blended.
3. Run `npm run check:sources`.
4. Preview quickly with the variable fonts only: `python3 scripts/build-fonts.py --family=sans --fast`.
5. Look at the result in Thin, Regular and Black, at a large size and at 14 px.
6. Run the full build: `npm run build:fonts`.
7. Commit `sources` and `fonts` together.

Do not edit the files in `fonts` by hand. They are generated.

Accented letters are stored as complete outlines. If you change a base letter such as `a`, update its accented versions as well.

## Check your work

```sh
npm run check         # formatting, text and versions
npm run check:sources # weights match each other
npm run check:fonts   # coverage, metrics and names
npm run build         # builds the npm packages
npm test
npm run test:integration   # installs the packages in a new Next.js app
```

GitHub runs the same checks on every pull request, plus the Google Fonts checks.

## Pull requests

Titles follow `type(scope): summary`:

```text
fix(serif): widen the lowercase g
feat(sans): add Vietnamese
docs: explain the italic entry points
```

- Types: `feat`, `fix`, `docs`, `chore`, `ci`, `build`, `test`, `refactor`, `perf`, `revert`, `deps`
- Scopes (optional): `sans`, `serif`, `mono`, `packages`, `sources`, `repo`, `deps`

If you changed the fonts or packages, run `npx changeset` and commit the file it creates. Choose:

- **patch** for corrections that do not change line breaks
- **minor** for new characters, features or entry points
- **major** for changes to widths, line height or existing imports

Add yourself to `CONTRIBUTORS.txt` in your first pull request.

## Releases

Maintainers do not publish by hand. When changesets reach `main`, a "Version packages" pull request appears with the new version, the changelog and rebuilt fonts. Merging it publishes the npm packages and creates a GitHub release.

## License of contributions

The project uses the [SIL Open Font License 1.1](LICENSE.txt). By contributing you agree that your work is published under it, and you confirm that you have the right to do so. Do not copy outlines from other fonts unless their license allows it, and say so in the pull request.
