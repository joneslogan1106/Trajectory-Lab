# Dedicated repository + one-click deployment

## Create the repository

Create a new **public** repository named `Trajectory-Lab` under your GitHub account. Do not reuse the Obsidian vault repository. Leave the new repository empty (no README/license/gitignore) so the first push is clean.

## Push this project

From the extracted project directory in Chromebook Linux Terminal:

```bash
git init -b main
git add .
git commit -m "Initial Trajectory Lab web application"
git remote add origin https://github.com/YOUR-USERNAME/Trajectory-Lab.git
git push -u origin main
```

## Enable Pages

1. Open the repository's **Settings → Pages**.
2. Under **Build and deployment**, choose **GitHub Actions**.
3. In **Settings → Actions → General → Workflow permissions**, allow read and write permissions for `GITHUB_TOKEN` (the workflow commits downloaded assets into this repository).
4. Open **Actions** and watch **Build media and deploy Trajectory Lab**.
5. The first run vendors Three.js, downloads the selected video and still assets, renders the two campaign briefings, commits the assets to the repository, and deploys the site.
6. When the deployment completes, open `https://YOUR-USERNAME.github.io/Trajectory-Lab/`.

The workflow needs `contents: write` to commit downloaded assets and `pages: write` / `id-token: write` to publish. These are declared in the workflow. Do not disable the workflow's write permission.

## After the first build

The media files and generated briefing videos are in `media/video/` and `media/stills/` in the repository. Future users do not need to download footage separately. To change narration, only replace the two WAV files in `voice/` and push; the workflow regenerates the finished briefing films.
