# rafizrayhan.github.io

My football analytics portfolio: every project grouped by section, with full stories for the featured ones.

**Live:** https://rafizrayhan.github.io

## How it's organised

| Path | What it is |
|---|---|
| `data/projects.json` | Every project, its section, summary and links, plus the Writing list |
| `content/<slug>.md` | The full story for a project (title, standfirst, data, tools, links, then the text) |
| `assets/img/<folder>/` | Charts and screenshots used in the stories |
| `build.py` | Turns the two above into `index.html` and `projects/<slug>/index.html` |

## Adding a project

The site rebuilds itself on GitHub (see `.github/workflows/build.yml`): upload new or changed files and the live site updates in about a minute. Progress shows in the **Actions** tab. A red cross means the build failed and the live site has not changed.

1. **Article:** copy any file in `content/`, rename it `<slug>.md` (lowercase, words joined by hyphens) and fill in the top section:
   - `title`: the headline
   - `short`: one or two sentences shown under the headline
   - `card`: one short line for the project card
   - `section`: one of `analysis`, `recruitment`, `models`, `stories`, `research`, `bangladesh`, `archive`
   - `image`: the main chart, e.g. `my-project/main.png`
   - `thumb` (optional): a picture for the home-page card and link previews, e.g. `thumbs/my-project.jpg` (1200 x 750). Without it, `image` is used.
   - `data`, `tools`: shown in the article's details box
   - `links`: `Label|URL`, one line per link (e.g. `links: Code on GitHub|https://github.com/...`)
   Then write the text below the closing `---`. Use `## Heading` for headings and `**bold**` for bold.
2. **Charts:** put them in `assets/img/<folder>/`. In the article, `![Caption text.](<folder>/chart.png)` becomes a chart with that caption (click to enlarge works automatically).
3. **Register it:** add `{"slug": "<slug>", "section": "<section>", "title": "<short title>", "year": 2027}` to `projects` in `data/projects.json`. Add `"featured": 7` (or another number) only if it should appear in "Start here" on the home page.

To build on your own computer instead: `pip install markdown pillow`, then `python build.py`.

Fonts: Big Shoulders Display and Figtree (SIL Open Font License, see `assets/fonts/`).
