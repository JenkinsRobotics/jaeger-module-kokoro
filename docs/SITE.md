# docs/ — the JaegerKokoroTTS project page

`index.html` is the public page for this repository: JaegerKokoroTTS, the
Kokoro text-to-speech module that fills the `tts` slot of JaegerOS. It is
published at <https://jenkinsrobotics.github.io/jaeger-module-kokoro/>.

## Source and publication

- **Source:** `docs/index.html` on `master`. Edit it on `dev`; it reaches
  `master` with a release.
- **Published copy:** the root of the `gh-pages` branch holds a copy of
  `docs/index.html` as `index.html`. GitHub Pages serves that branch.
  After the page changes on `master`, copy the file to the `gh-pages`
  root and push that branch. Keep this route; do not switch Pages to a
  different branch or folder without updating this file.
- `SITE.md` is not published. It stays in `docs/` on `master` and `dev`.

## Template

The page is built on the Jaeger ecosystem site template,
`docs/index.html` in
[Jaeger-Template](https://github.com/JenkinsRobotics/JaegerTemplate).
The `<style>` and `<script>` blocks, the section order (nav, hero, what
it is, capabilities, architecture, install, roadmap, footer) and the
class names match the template. Leave the `:root` CSS variables alone so
the page looks like the other Jaeger pages.

Two deliberate differences from the template's CSS. First, `.wordmark`
uses `font-size: clamp(22px, 6vw, 48px)` where the template has
`clamp(36px, 7vw, 56px)`: at the template's size the 15-letter name
`JaegerKokoroTTS` makes the hero wider than a phone and its text is cut
off at the right edge. Second, shared with the other module pages: `.install-grid` uses `grid-template-columns: minmax(0, 1fr)`
and `.step` has `min-width: 0`, so a long command scrolls inside its box
and the page does not scroll sideways on a phone.

All CSS and JavaScript are inline. The only external asset is the Jenkins
Robotics logo.

## Where the claims come from

Every statement on the page comes from this repository. When one of
these changes, change the page with it:

| On the page | Source |
|---|---|
| Version, licence, Python range | `jaeger_kokoro_tts/__init__.py`, `LICENSE`, `pyproject.toml` |
| Release date | the date of the release tag (`git tag --sort=-creatordate`) |
| Capabilities | `README.md` and the code it describes |
| Release notes, test counts, what was not run | `dev/docs/reality/STATUS.md` |
| Topics, tool, identity | `jaeger_kokoro_tts/module.yaml` |
| Install commands | `README.md`; the JaegerOS commit is the one in `.github/workflows/ci.yml` |
| Sound bank contents | `jaeger_kokoro_tts/sounds/README.md` |

Rules:

- Things that work in the release go in solid `feature` cards.
- Things the README or STATUS says are not done, not run or not checked
  go in the dashed `feature dev` cards under "not in this release", with
  a `pill dev` label such as `not available`, `not run` or `partial`.
- The status badge reads `Release <version> · <tag date> · source release · <licence>`.
- Write plain, specific sentences. No claim without a source in the
  repository, and no superlatives.
- Do not say the package is on PyPI until
  `https://pypi.org/pypi/jaeger-kokoro-tts/json` returns 200.
- Check every external link returns 200 before publishing.
- Exactly one `<h1>`, an `alt` on every `<img>`, and no `{{` left over
  from the template.

## Checks before committing

```bash
grep -c '{{' docs/index.html        # expect 0
python3 -c "import html.parser,sys; html.parser.HTMLParser().feed(open('docs/index.html').read())"
git diff --check
```

Then open the page at 1280 px and 390 px wide and confirm it does not
scroll sideways.
