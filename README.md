# chunshen1987.github.io

Personal academic homepage of Chun Shen, built with [Hugo](https://gohugo.io/) and the
[HugoBlox Academic CV](https://github.com/HugoBlox/theme-academic-cv) theme.

## Layout

| What | Where |
| --- | --- |
| Profile, bio, links, experience, education, awards | `data/authors/chun-shen.yaml` (photo: `assets/media/authors/chun-shen.jpg`) |
| Homepage sections | `content/_index.md` |
| Experience / teaching / awards page | `content/experience.md` |
| Publications (one folder per arXiv ID, with `featured.png`) | `content/publications/<arxiv-id>/index.md` |
| News items (one folder each, with `featured.*`) | `content/news/<yyyy-mm-slug>/index.md` |
| CV PDF and other static files | `static/` (e.g. `static/cv/CV_ChunSHEN.pdf`) |
| Site settings, menu | `config/_default/` |

### Adding a paper

Copy an existing folder in `content/publications/`, rename it to the arXiv ID, replace
`featured.png`, and edit `index.md`. Set `featured: true` to show it under
"Highlighted Publications" on the homepage. Setting `hugoblox.ids.arxiv` / `doi` creates the
Preprint / DOI buttons automatically.

### Adding news

Copy a folder in `content/news/`, change the date, title, summary, link and image.

## Local preview

Requires Hugo extended (≥ 0.163), Go, Node.js and pnpm.

```sh
brew install hugo go pnpm
pnpm install
hugo server        # http://localhost:1313
```

## Deployment

Pushing to `master` triggers `.github/workflows/deploy.yml`, which builds the site with the
Hugo version pinned in `hugoblox.yaml` and deploys it to GitHub Pages. In the repository
settings, **Pages → Build and deployment → Source** must be set to **GitHub Actions**.
