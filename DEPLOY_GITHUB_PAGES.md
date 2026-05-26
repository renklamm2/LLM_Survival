# How To Deploy A Project To GitHub Pages

This is how Lauren's static HTML projects become live, shareable URLs. Follow it literally. Do not invent steps. Do not switch hosts.

The hosting platform is **GitHub Pages**. It is free, it serves static HTML, and Lauren's projects already use it.

---

## Prerequisites (Verify Before Deploying)

1. The project folder is a git repo (`.git` folder exists).
2. The repo has an `origin` remote on GitHub. Verify with:
   ```powershell
   git remote -v
   ```
3. The repo contains an `index.html` at its root. (GitHub Pages serves `index.html` as the default page.)
4. The repo contains a `.nojekyll` file at its root. **This file must exist.** It tells GitHub Pages "do not run Jekyll on this site", which prevents underscores-prefixed files and some folders from being silently ignored.

If `.nojekyll` is missing, create it as an empty file:

```powershell
New-Item -ItemType File -Name ".nojekyll" -Force
```

---

## First-Time Deploy (New Repo)

If the project has never been pushed to GitHub before:

```powershell
git init
git add .
git commit -m "Initial commit - <project description and date>"
git branch -M main
git remote add origin https://github.com/renklamm2/<repo-name>.git
git push -u origin main
```

Then on GitHub.com:

1. Open the repo's **Settings**.
2. In the left sidebar, click **Pages**.
3. Under **Source**, select **Deploy from a branch**.
4. Pick branch **`main`** and folder **`/ (root)`**.
5. Click **Save**.

Within ~1 minute, the live URL will be:

```
https://renklamm2.github.io/<repo-name>/
```

---

## Re-Deploying After Edits (The Common Case)

This is what you'll do 99% of the time. Just commit and push &mdash; GitHub Pages automatically rebuilds.

```powershell
git status
git add .
git commit -m "Short clear description of what changed"
git push
```

Wait ~30&ndash;60 seconds. Refresh the live URL. You may need to **hard-refresh** (`Ctrl+Shift+R`) to bypass browser cache.

---

## Verifying The Deploy

1. Open the live URL in a browser.
2. If the page is blank, view source (`Ctrl+U`) to see if HTML loaded at all.
3. If you see "404 - File not found", check that `index.html` exists at the **root** of the repo (not inside a subfolder).
4. If your CSS or images look broken, you probably linked them with an absolute path (`/styles.css`). Use **relative paths** (`styles.css` or `./styles.css`) so the project works under a subpath like `/Drama/`.

---

## Multi-Page Project Structure

Lauren's projects typically have a small set of sibling pages. They link to each other with **relative paths**, never absolute:

```
index.html                ->  https://renklamm2.github.io/<repo>/
performance-data.html     ->  https://renklamm2.github.io/<repo>/performance-data.html
student-impact.html       ->  https://renklamm2.github.io/<repo>/student-impact.html
theatre-educator.html     ->  https://renklamm2.github.io/<repo>/theatre-educator.html
```

In HTML, link to them like this (relative, no leading slash):

```html
<a href="performance-data.html">SOL Growth Data &rarr;</a>
```

**Not** like this:

```html
<a href="/performance-data.html">SOL Growth Data &rarr;</a>   <!-- WRONG: breaks under /repo/ subpath -->
```

---

## What Is In `.gitignore` (And Why)

Lauren's projects ignore:

```gitignore
# OS
.DS_Store
Thumbs.db

# Editors
.vscode/
.idea/

# Source Word doc kept locally; not needed on Pages
*.docx
```

If you create a new project, copy this. Do **not** ignore HTML, CSS, JS, PDFs, or images &mdash; those need to ship.

---

## What NOT To Do

- **Do not** switch host. No Netlify, no Vercel, no Cloudflare Pages, no AWS. GitHub Pages only.
- **Do not** add a build step (Webpack, Vite, Parcel, npm scripts). The whole point is "open `index.html` and it works".
- **Do not** delete `.nojekyll`. The site will partially break without it.
- **Do not** use absolute paths in `<a href>`, `<link href>`, `<img src>`, or `<script src>`.
- **Do not** force-push. If GitHub rejects your push, run `git pull --rebase` first (see `GIT_COMMIT_GUIDE.md`).
- **Do not** rename `main` to something else. GitHub Pages is configured against `main`.
- **Do not** commit a `node_modules/` folder. There is no node toolchain on these projects.

---

## If The Live Site Is Wrong

In order, check:

1. **Did the push succeed?** `git log --oneline -3` should show your commit. `git status` should say "Your branch is up to date with 'origin/main'."
2. **Did GitHub finish building?** Open the repo on GitHub -> **Actions** tab. The most recent "pages build and deployment" run should be green. If it's still yellow, wait. If it's red, click in to see the error.
3. **Browser cache.** Hard-refresh with `Ctrl+Shift+R`.
4. **Wrong path.** Confirm the file exists at the path you typed in the URL. GitHub Pages is case-sensitive: `Index.html` is not the same as `index.html`.
5. **Settings -> Pages** still points to `main` / root.

If all five are fine and the site still looks wrong, **stop and ask the user**. Do not start deleting things to "fix" it.
