# Build validation — Trajectory Lab web package

## Checks performed in this environment

- `node --check app/main.js`: passed.
- Python compilation of `prepare_media.py` and `build_cinematics.py`: passed.
- HTML parser check: 58 IDs found; all 54 statically referenced JavaScript IDs exist.
- Local import map paths and Pages-relative media paths reviewed.
- Three.js renderer is now a WebGLRenderer with perspective camera, OrbitControls, lights, Earth sphere, atmosphere shell, star field, launch stand, and a grouped Shuttle mesh assembly.
- Vehicle laboratory moves the same WebGL canvas between Flight Deck and Vehicle Lab; camera presets and component groups are shared.
- FFmpeg cinematic assembly pipeline exercised end-to-end using synthetic test footage and stills; both briefing MP4s rendered successfully. Voice-mix path also exercised with a synthetic WAV and produced a 91-second output.
- GitHub Actions workflow reviewed for local Three.js vendoring, media retrieval, FFmpeg rendering, repository commit, and Pages deployment.

## Not verified here

This execution environment has no outbound DNS/network access, so the media binaries and npm package could not be downloaded into this ZIP. The first GitHub Actions run performs those downloads and commits the resulting files. Because the actual Three.js package is fetched by that workflow, a full live browser/WebGL test against the final vendored dependency could not be performed here. The GitHub Actions run is the first integration test and should be checked in the Actions log before considering the site published.

The current flight telemetry remains an illustrative ascent-only demonstration. It is not a full six-degree-of-freedom Shuttle mission simulation and does not implement validated OMS, orbital coast, entry, or landing guidance. The 3D vehicle is a detailed procedural mesh assembly, not engineering-grade CAD. These limitations are stated in README and the UI footer.
