# Vendored axe-core

`axe.min.js` is the unmodified minified build of
[axe-core](https://github.com/dequelabs/axe-core) **4.14.1** by Deque Systems,
taken from the npm package `axe-core@4.14.1` (`npm pack axe-core@4.14.1`).

- SHA-256 of `axe.min.js`:
  `29348999450cdf2849a8e70b7912fc2da85a849da39c0d0d5394f51d4a9ed95c`
- License: Mozilla Public License 2.0 (see `LICENSE`); bundled third-party
  notices are in `LICENSE-3RD-PARTY.txt`.

It is used only by `tests/test_wcag.py`, which injects it into pages of a test
instance of the app running in headless Chromium. It is committed so the
WCAG audit runs offline; it is not part of the app and is never served by it.

To upgrade: `npm pack axe-core@<version>`, copy `package/axe.min.js`,
`package/LICENSE` and `package/LICENSE-3RD-PARTY.txt` here, and update the
version and checksum above.
