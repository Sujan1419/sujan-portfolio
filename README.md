# Sujan Nelapati — Cinematic Portfolio

Deployment-ready edition of V8 Mentoring. The HTML, CSS, JavaScript, portrait, workshop photos and three public résumé PDFs are unchanged. No database, API keys or environment variables are needed by this project.

## Local run (Windows PowerShell / VS Code)

Open the extracted `sujan-portfolio` folder (the folder containing `app.py`). Python 3.12 or newer is recommended.

```powershell
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000.

## First GitHub push

Git must be installed on your computer. This ZIP includes an initialized `.git` directory on branch `main` with no commits or remote; it does not include account credentials. If Windows hides the directory, use `Get-ChildItem -Force` or `git status` to check it. If your extractor omits it, run `git init -b main` first.

Create an empty GitHub repository named `sujan-portfolio` (do not initialize it with README, license or .gitignore). Private is fine; connect Vercel to the repository with permission. Check the intended repository is Sujan's, not Sekhar's existing portfolio. Then run:

```powershell
git status
git add .
git commit -m "Initial Sujan portfolio deployment"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/sujan-portfolio.git
git remote -v
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. If Git asks for your identity, set `git config user.name "Your Name"` and `git config user.email "your-email@example.com"` and retry the commit. If the remote is already populated, clone it and copy the project files into that clone, preserving its `.git` directory; do not force push.

## Vercel

1. Visit https://vercel.com/new and import the Sujan repository, or connect it to Sujan's existing Vercel project (not Sekhar's).
2. Root Directory: repository root (the directory with `app.py` and `vercel.json`); Framework Preset: Flask. Leave build/install/output overrides unset. Production branch: `main`.
3. Deploy. No environment variables are required. Subsequent pushes to the connected production branch trigger new deployments.
4. Check the live home, refresh intro, scrolling, seven projects, gallery, game, all three résumé links and contact links.

Vercel automatically recognizes Flask's `app` entry point. Assets are in `public/static/` for CDN serving; the existing `/static/...` URLs are unchanged. Local Flask serves the same directory. The configuration includes `index.html` in the function bundle. Do not commit a local `.vercel/` folder, credentials, or virtual environment.

Official docs: https://vercel.com/docs/frameworks/backend/flask

## Later updates

```powershell
git add -A
git commit -m "Update portfolio"
git push origin main
```
