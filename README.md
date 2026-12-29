# romanschmied.github.io

Personal hub (`/`) and canonical archive for **Foresight from the Backend** (`/foresight/`), built with a minimal Python static site generator (`build.py`) and deployed via GitHub Actions.

## Local Preview

```bash
python3 build.py --drafts
python3 -m http.server 8000 --directory _site
```

Then open `http://localhost:8000/` or `http://localhost:8000/foresight/`.

## Publishing a New Essay

1. Draft locally inside the git-ignored folder `foresight/drafts/<nn>-<slug>/` with `index.md` (`draft: true`) and co-located images; preview with `python3 build.py --drafts`.
2. Optional mathematical notes go below a `<!-- appendix -->` divider using standard `$...$` and `$$...$$` LaTeX.
3. On publish day, remove `draft: true`, move the folder into `foresight/posts/<nn>-<slug>/`, commit, and `git push` to `main` — GitHub Actions builds and deploys automatically.
