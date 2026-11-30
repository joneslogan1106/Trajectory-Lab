# Trajectory Lab

A dedicated GitHub Pages project for the Challenger and Columbia mission-director simulation. This is a browser application built with Three.js/WebGL. It is not a NASA operational flight system or a certified flight dynamics package.

## Quick deployment

1. Create a new **public** GitHub repository named `Trajectory-Lab` (or another name you prefer).
2. Upload/push the contents of this folder to the repository's `main` branch. Keep the `.github/workflows/pages.yml` file.
3. In GitHub, open **Settings → Pages** and select **GitHub Actions** as the publishing source.
4. Open **Actions** and run **Build media and deploy Trajectory Lab**, or push a commit to `main`.
5. The workflow downloads the preselected NASA/public-domain media, renders the two briefing films, commits the media into the repository, and deploys the website.
6. Your URL will be `https://YOUR-USERNAME.github.io/Trajectory-Lab/`.

The first workflow run needs internet access and may take several minutes because it downloads Three.js and the selected footage. This build environment could not fetch binary media, so the binaries are intentionally retrieved by the first GitHub Actions run rather than falsely included as empty placeholders. The workflow commits the downloaded clips, locally vendored Three.js, and generated briefing MP4s into the dedicated repository. After that first successful run, the media is physically present in the repository and the website plays same-origin local files, not remote video embeds. You do not have to download or splice the clips yourself.

## Voice-only workflow

You should not need to edit the video sequence. To replace narration:

- Generate `challenger.wav` from `voice/CHALLENGER_VOICE_SCRIPT.md` with VoiceLab.
- Generate `columbia.wav` from `voice/COLUMBIA_VOICE_SCRIPT.md` with the same narrator/voice settings.
- Put the WAV files in `voice/challenger.wav` and `voice/columbia.wav`.
- Commit and push them. GitHub Actions rerenders the briefings and redeploys the site.

Use PCM WAV, 48 kHz. If a voice file is absent, the build still produces the picture edit with a silent audio track.

## 3D renderer

`app/main.js` uses Three.js 0.170.0 and its bundled OrbitControls add-on. Both are loaded from the local `vendor/three/` directory; there is no CDN dependency for the 3D renderer. The 3D vehicle is built as a real Three.js mesh assembly: orbiter fuselage, nose, cockpit glazing, delta wings, vertical stabilizer, thermal underside, External Tank, twin SRBs, main engine bells and OMS pods. It supports orbit/zoom camera controls, external/orbital/flight-deck camera presets, component inspection and exploded assembly view.

The first release uses procedural geometry rather than an imported engineering-grade CAD model. The Earth surface is a stylized generated texture, not a NASA Blue Marble texture. The visual vehicle is a representative Shuttle stack, not dimensionally certified CAD. Three.js is vendored into the repository by the first Actions build; the renderer then loads locally. The optional Google Fonts dependency has been removed so the core UI uses local system fonts.

## Flight model boundary

The interface includes a live illustrative ascent telemetry demonstration. It is not yet a validated 6-DOF Shuttle model, complete OMS/entry/landing guidance system, or historically faithful full-duration mission. Do not treat its outputs as flight performance data. The historical investigations and training scenarios are separate.

## Local preview

Because this uses browser ES modules, serve it over HTTP rather than opening `index.html` as `file://`. For local preview before the first GitHub Actions run, run the setup script once. It downloads Three.js and places both the core module and OrbitControls in the exact paths referenced by the import map.

```bash
chmod +x setup_local.sh
./setup_local.sh
python3 -m http.server 8000
```

Then open `http://127.0.0.1:8000`.
