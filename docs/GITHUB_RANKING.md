# GitHub discoverability ("ranking") checklist

These are **manual repository-owner steps** on github.com. Nothing in this
document is applied automatically, and no step guarantees stars or search
ranking — they make the project easier to find, understand, and trust.

## Repository settings (Settings → General / About)

- [ ] **Description** (keep it keyword-rich and honest):
  `Defensive PHP/web-shell static analysis tool — CLI + desktop GUI, SARIF export, allowlists and CI exit codes for authorized triage`
- [ ] **Website:** link to the documentation or GitHub Pages site once it exists.
- [ ] **Topics** (About → Topics), suggested set:
  `web-shell`, `webshell-detection`, `php-security`, `static-analysis`,
  `malware-triage`, `security-scanner`, `incident-response`, `sarif`,
  `python`, `pyside6`, `blue-team`, `dfir`
- [ ] **Social preview image** (Settings → Social preview): upload a
  1280×640 image with the ShellHunt name, shield mark, and one-line
  description. Use a real screenshot, not a concept render.
- [ ] Enable **Discussions** for questions and show-and-tell.
- [ ] Enable **Issues** with the templates in `.github/ISSUE_TEMPLATE/`.
- [ ] Consider **GitHub Pages** (Settings → Pages) publishing the docs
  (`README.md`, `USER_GUIDE.md`, `INSTALL.md`) as a small site.

## README and media

- [ ] Replace the concept dashboard preview with **real screenshots** of
      the current GUI (overview, findings, a sample report) and label
      sample data as sample data.
- [ ] Add a short terminal demo (GIF or asciinema) of a CLI scan of
      `lab_webroot`, including `--sarif` and `--fail-on`.
- [ ] Publish a sanitized **sample report** (JSON/HTML/SARIF) from the lab
      fixtures so visitors can see output without installing.
- [ ] Keep the version note accurate: source version vs. latest
      published release/installer.

## Releases

- [ ] Cut a real **v3.3.0 release** only when the Windows installer and
      portable build are built from the tagged source; attach checksums
      (SHA-256) for every asset.
- [ ] Write release notes from `CHANGELOG.md`; mark pre-releases as such.
- [ ] Consider publishing the CLI to **PyPI** as `shellhunt-pro` (check
      name availability first) so `pip install shellhunt-pro` works, and
      add the PyPI badge to the README only after it is live.

## Community and trust signals

- [ ] Add `good first issue` / `help wanted` labels and a few small,
      well-scoped starter issues (new detection rules, docs fixes).
- [ ] Respond to issues and Discussions; pin a roadmap issue.
- [ ] Keep CI green: tests badge, CodeQL, and Dependabot PRs reviewed.
- [ ] Share releases where defenders actually are (e.g. relevant
      subreddits, DFIR/blue-team communities, a short blog post) with a
      clear defensive-use framing. Do not buy stars or use fake engagement;
      GitHub removes artificial activity and it destroys trust.

## Measuring

- [ ] Watch Insights → Traffic (views, clones, referrers) after each
      release or post, and note which channel actually brings users.
