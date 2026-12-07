# Website setup

The checked-in HTML files are the source of the published site. Edit `index.html`
for the homepage, `projects/index.html` for projects, and the other page folders
for their corresponding pages. The old Jekyll source files under `_pages`,
`_posts`, and other underscore-prefixed folders remain in the repository for
reference; they are not used by the deployment workflow. Running `jekyll serve`
against this mixed checkout can render a different page because both copies
claim the same URL.

The projects page uses numbered tabs. To add a project, add a new
`<div class="tab-content">` inside `.projectcontainer` and a matching
`<button class="tab-button" data-tab="N">` inside `.tabs`. `N` is the project's
zero-based position among the tab panels. Keep exactly one panel and button
marked `active`.

## Preview locally

From the parent directory of this repository, run:

```bash
python3 -m http.server 4000
```

Open `http://localhost:4000/myportfolio/`. This path matters because the links
in the checked-in HTML use `/myportfolio/` as their base URL.

## Publish

Pushing to `main` runs `.github/workflows/deploy.yml`. It copies the checked-in
site files to `_site`, uploads them as a Pages artifact, and deploys that
artifact directly. Set repository **Settings → Pages → Build and deployment →
Source** to **GitHub Actions**. The older `gh-pages` branch is no longer the
publishing source.

To inspect the exact deployment artifact locally, run:

```bash
python3 bin/build_static.py
```
