# Video pipeline

How the explainer videos for the YouTube tasks are made. First video: `bank-statement-to-tally/` (8 Dec 2026).

Format: 1920×1080, 30 fps. A synthetic presenter sits in a circle at the bottom right, the rest of the screen is slides built from real product screens, with word-timed captions and a quiet music bed.

## Steps

1. **Script.** One scene per paragraph, written from what the product actually shows on screen. No rupee price, no claim the product screen does not support.
2. **Screens.** Playwright screenshots of the test app at 1600×900, device scale 2. Element positions are recorded at capture time so highlights and zooms can point at them. The test-app address and login never go in this repository; the capture scripts stay outside it.
3. **Voice.** ElevenLabs, voice "Karan - Calm and Authoritative", one clip per scene. The run status returns per-word timings, which drive captions and every on-screen cue.
4. **Presenter.** HeyGen Avatar IV (through OpenRouter's video API, or ElevenLabs' `heygen-avatar4` node) from one still image plus each scene's voice clip, 1:1, 1080p. Extracted to 640×640 JPEG frames at 30 fps.
5. **Music.** ElevenLabs Music, instrumental, a little longer than the video.
6. **Composition.** `index.html` is one page driven by a paused GSAP timeline. `window.seek(t)` puts every element, the caption line and the presenter frame at time `t`. `data.js` holds word timings and presenter frame counts.
7. **Render.** `render.js` opens the page in Chromium (Playwright), seeks frame by frame and saves a JPEG per frame, four pages in parallel. `build.sh` then places the voice clips on the timeline, ducks the music under them and encodes with ffmpeg.

```bash
video/build.sh <work-dir> out.mp4
```

`<work-dir>` needs `index.html`, `render.js`, `data.js`, `shots/`, `logo/`, `pres/s1..sN/`, `audio/s1..sN.mp3`, `audio/music.mp3` and `node_modules/gsap`. Media files are not committed.

## Notes

- Remotion was the first choice for step 6 and 7. It needs a paid company licence for larger companies, so the renderer here is plain HTML, GSAP and Playwright, which has no licence condition.
- Brand font is Helvetica Neue. It is not installed on the build machine, so text renders in Inter. Drop the font files in and change the two `font-family` lines in `index.html` to switch.
- Preview single frames without a full render: `node render.js index.html prev --times 5,33.2,84.6`.
- Scene start times (`ST`), scene lengths (`DUR`) and the total (`END`) at the top of the script block in `index.html` must match `STARTS` and `END` in `build.sh`.
