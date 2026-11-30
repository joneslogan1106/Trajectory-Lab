# VoiceLab handoff

The picture edits, footage, transitions, titles, and sound bed are prepared by the repository workflow. The only media customization intended for the project owner is narration.

1. Use the included `CHALLENGER_VOICE_SCRIPT.md` and `COLUMBIA_VOICE_SCRIPT.md` in VoiceLab.
2. Use the same neutral American documentary voice for both campaigns.
3. Export WAV, PCM, 48 kHz.
4. Name the files exactly `challenger.wav` and `columbia.wav`.
5. Put them in this `voice/` directory and push the commit.

The Actions workflow automatically rebuilds both finished briefing MP4s and redeploys GitHub Pages. If the WAV files are absent, the picture edits are still built with a silent audio track. No manual video splicing is required.
