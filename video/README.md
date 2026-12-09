# Video pipeline

How the explainer videos and Shorts for the YouTube tasks are made. The daily video agent follows `docs/agents/video-agent.md`; this page is the map.

Format: one long video (1920×1080, 30 fps) and one to four Shorts (1080×1920) cut from it. A synthetic presenter sits in a circle, the rest is slides built from real product screens, with word-timed captions and a quiet music bed.

## Parts

| Part | Where | What it does |
|---|---|---|
| Engine | `video/engine/` | `comp.html` draws any video from a `spec.json`, wide or tall. `render.js` saves it frame by frame. `SPEC.md` is the spec reference. |
| Task groups | `video/groups.json` | Which video tasks one long video answers, and the order. |
| Settings | `video/config.json` | Spend caps, lengths, voice, presenter, music, words that may never appear. |
| Picking | `scripts/video/pick.py` | Preflight (login present, budget) and the next group with everything the script writer needs. |
| Screens | `scripts/video/app.js` | Logs in to the test app, takes 3200×1800 captures and records where elements are. |
| Voice | `scripts/video/voice_collect.py` | Collects the ElevenLabs clips and word timings into the work folder. |
| Presenter | `scripts/video/presenter.py` | HeyGen Avatar IV through OpenRouter, one clip per scene, cut into frames. Checks the caps first. |
| Build | `scripts/video/build.py` | `prepare`, `stills`, `check`, `render`: long video, Shorts, thumbnail. |
| Gate | `scripts/video/gate.py` | The checks a video must pass before it may be published. |
| Publish | `scripts/video/publish.py` | Uploads as public, confirms, marks the tasks Live, writes the ledger. Resumes after YouTube's daily limit. |
| Library | `scripts/video/lib_push.py` | Shared screens, kept in storage and reused by later videos. |

## Reused from video to video (this is what keeps the cost down)

- The engine and both layouts: no design work per video.
- The Shorts: cut from the long video's frames, voice and presenter clips. No generation cost.
- The closing scene (`closing-v1`): its voice and presenter clip are made once.
- The music bed, the presenter still, the screen library.

What is paid for each time: the presenter clips (about $0.05 a second of narration) and the voice (about a third of a cent a second).

## Where things are kept

- Work files: a temporary folder per run. Nothing heavy is committed.
- Shared library (presenter still, music, closing scene, screens): Supabase storage, bucket `blog-images`, under `video/lib/`.
- Finished files waiting for YouTube's upload limit: `video/out/<run>/` in the same bucket, removed once live.
- Ledger: table `aeo_video_runs` (one row per run: status, spend, links). Tasks: `aeo_rec_tasks`.
- Record of each published video: `video/<slug>/spec.json` and `youtube.md`, and a copy in storage under `video/specs/`.

## Notes

- Remotion was the first choice for the renderer. It needs a paid company licence for larger companies, so the renderer is plain HTML, GSAP and Playwright.
- Brand font is Helvetica Neue. It is not installed on the build machine, so text renders in Inter.
- The first video (`bank-statement-to-tally/`) was built by hand on 8 Dec 2026; `index.html`, `data.js` and `render.js` there are that hand-built version, kept for reference. `spec.json` is the same video in the engine's format.
- The YouTube connection can upload and set thumbnails but cannot edit or remove a video. Every upload is marked "altered or synthetic content".
