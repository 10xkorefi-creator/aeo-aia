# Video spec reference

One video = one `spec.json`. The page `comp.html` draws everything from it, in two layouts:

- wide, 1920×1080: the long video.
- tall, 1080×1920: one Short per entry in `shorts`, cut from a run of scenes of the same video (re-laid out, not cropped).

Never edit `comp.html` for a single video. If the spec cannot express something, leave it out.

A complete worked example is `video/bank-statement-to-tally/spec.json` (7 scenes, 3 Shorts).

## What the page loads

`comp.html` sits in a working folder next to:

| File | Holds |
|---|---|
| `data.js` | `window.SPEC` (this spec), `window.VO` (word timings per scene), `window.CNT` (presenter frame counts), `window.BOXES` (element positions from the screenshots) |
| `shots/<name>.png` | app screenshots, 3200×1800 (a 1600×900 window at scale 2) |
| `pres/s<N>/0001.jpg…` | presenter frames for scene N, 640×640, 30 a second |
| `logo/`, `node_modules/gsap` | copied from `video/engine/` |

`VO` is `[{i, dur, words:[[word,start,end],…]}, …]`: `i` is the scene number from 1, `dur` the real length of that scene's voice clip in seconds (2 decimals), times in seconds from the start of the clip.

## Timing

Nothing in the spec is an absolute time. The page works it out from the voice:

- scene 1 starts at 0.6 s; each next scene starts 0.5 s after the previous voice clip ends;
- the video ends 2.54 s after the last clip ends.

`node render.js comp.html --info` prints the result (`ST` scene starts, `DUR` clip lengths, `END`, and for a Short `T0`, `T1`, `TE`). Use those numbers to place the audio; do not recompute them.

## Anchors: when things happen

Every `at`, `until`, `…_at` value is a moment inside its own scene, written one of these ways:

| Form | Means |
|---|---|
| `4.2` | 4.2 s after the scene's voice starts |
| `"w:ledger"` | when the word "ledger" starts being spoken |
| `"w:ledger#2"` | the second time it is spoken |
| `"w:net banking"` | when the phrase starts (words in a row) |
| `"e:statement"` | when the word (or last word of the phrase) ends |
| `"w:approve+0.3"`, `"w:one-0.12"` | with an offset in seconds |
| `"end-0.5"` | 0.5 s before the voice clip ends |

Words are matched without case or punctuation: write letters and digits only (`Let's` → `lets`, `twenty-four` → `twentyfour`, `PDF,` → `pdf`). Prefer word anchors: they stay right if the voice is recorded again. An anchor that matches nothing stops the build with a message naming the scene and the anchor. Nothing is ever dropped silently.

Text fields accept two marks: `*words*` draws the blue underline under those words, and `\n` breaks the line (where the field allows two lines).

## Top level

```json
{
  "slug": "bank-statement-to-tally",
  "topic": "Bank statement to Tally",
  "site": "aiaccountant.com",
  "scenes": [ … ],
  "shorts": [ … ],
  "thumb": { … }
}
```

| Field | Notes |
|---|---|
| `topic` | small label at the top of the wide video. Up to 40 characters. |
| `site` | shown on the outro and the Short's end card. Default `aiaccountant.com`. |
| `scenes` | 4 to 9 scenes, any order. Scene 1 is normally a `hook`, the last an `outro`. |
| `shorts` | see Shorts. |
| `thumb` | see Thumbnail. |

Every scene has:

| Field | Notes |
|---|---|
| `type` | `hook`, `cards`, `step`, `diagram` or `outro` |
| `text` | the narration for this scene, exactly as voiced |
| `presenter` | optional `false`: no presenter circle in this scene (no frames needed) |
| `captions` | optional `false`: no captions in this scene |

Captions come from the voice timings automatically (lines of up to 53 characters). "AI Accountant dot com" is written as the site address.

Scenes of type `hook` and `outro` are black with the presenter large on the right; the others are white with the presenter small at the bottom right. `step` scenes are numbered automatically ("STEP 2 OF 4") and drive the progress bar.

## `hook`: the opening statement

```json
{ "type": "hook", "text": "…",
  "problem": { "lines": ["A bank statement into Tally,", "one voucher at a time."], "at": [0, "w:one-0.12"] },
  "promise": { "lines": ["A full month of bank entries,", "in Tally *in minutes.*"], "at": ["w:here+0.12", "w:into#2-0.05"], "underline_at": "w:few-0.14" },
  "counter": { "n": 24, "unit": "Voucher", "slow": "By hand: this can take hours", "fast": "Done in a few minutes", "slow_at": "w:can", "fast_at": "w:in+0.02" },
  "check":   { "text": "And you still check every entry yourself.", "at": "w:and+0.03" } }
```

| Field | Notes |
|---|---|
| `problem.lines` | 1 or 2 lines, the pain. With 2 lines the first is grey. Up to 30 characters a line. `at`: one time per line (first defaults to 0). |
| `promise.lines` | 1 or 2 lines that replace the problem. Up to 30 characters a line. `at`: one time per line, required. `underline_at`: when the `*…*` underline draws (default 0.9 s after the last line). |
| `counter` | optional row of boxes that fills slowly, then all at once. `n` = how many items (boxes shown: up to 24), `unit` = the noun ("Voucher 3 of 24"), `slow` / `fast` = the two labels, up to 32 characters each. `slow_at` default 1.56 s after the last problem line; `fast_at` default 0.2 s before the underline. |
| `check` | optional one-line reassurance with a tick. Up to 45 characters. |

Lines that are a little too long are shrunk to fit; far too long fails the check.

## `cards`: 2 to 4 options side by side

```json
{ "type": "cards", "text": "…", "title": "Three ways to do it",
  "cards": [
    { "title": "Type it by hand", "body": "Every payment and receipt, entered as a voucher, one at a time.", "mini": "manual", "at": "w:one-0.1", "mini_at": "w:type" },
    { "title": "Import in TallyPrime", "body": "The bank statement import brings the lines in. You apply the ledgers yourself.", "mini": "rows", "at": "w:two-0.1" },
    { "title": "AI Accountant", "body": "Reads the statement and suggests the ledger for each line. You review and approve.", "mini": "auto", "at": "w:three#2-0.1", "mini_at": "w:suggest-0.04" } ],
  "pick": { "card": 3, "at": "w:lets-0.03" } }
```

| Field | Notes |
|---|---|
| `title` | up to 40 characters |
| `cards[].title` | up to 22 characters |
| `cards[].body` | up to 85 characters (80 with 4 cards) |
| `cards[].at` | when the card appears |
| `cards[].mini` | the small drawing: `manual` (one row filled slowly), `rows` (empty rows, the default), `auto` (all rows fill in blue). `mini_at`: when the fill runs. |
| `pick` | optional: at `at`, card number `card` gets the blue ring and the others fade |

## `step`: the app walkthrough

A side panel (step label, title, optional numbers and bullets) and an app window showing screenshots, with zooms, highlights and a cursor.

```json
{ "type": "step", "text": "…", "title": "Upload the statement", "shot": "h1_bank_list",
  "cam": { "z": 1.22, "to": [820, 400] },
  "stats":   [ { "n": 24, "cap": "transactions\nin the statement", "at": "w:twentyfour-0.16" } ],
  "bullets": [ { "text": "Pick the bank ledger from your Tally", "at": "w:choose" },
               { "text": "Drop in the statement", "at": "w:then", "badges": ["PDF", "Excel", "CSV"], "badges_at": ["w:pdf", "w:excel", "w:csv"] } ],
  "cues": [ … ] }
```

| Field | Notes |
|---|---|
| `title` | up to 26 characters |
| `shot` | the screenshot the window opens on (name without `.png`) |
| `cam` | optional starting view: `z` zoom (1 = whole screen), `to` centre point |
| `stats` | optional, up to 2 numbers that count up. `n` whole number, `cap` two lines of up to 16 characters |
| `bullets` | up to 4. `text` up to 48 characters, optional `sub` (grey second line, up to 36), optional `badges` (up to 3 short labels) with `badges_at` |

The side panel must end above the presenter. Roughly: 4 one-line bullets, or 2 numbers and 3 bullets. The check reports a panel that is too long.

### Positions

All positions are in screenshot coordinates: 1600 wide, 900 high.

- A box is `[x, y, width, height]` or a name from `BOXES` written as a dotted path, for example `"drawer.ledger"` or `"review.rows.3.ledger"`.
- A point is `[x, y]`, or a box (its centre is used).

Use names where capture recorded them; an unknown name stops the build.

### Cues

Each cue is `{ "at": <anchor>, "do": "<kind>", … }`. They run in the order of their times; where two things overlap, the later one in the list is drawn on top.

| `do` | Fields | What it does |
|---|---|---|
| `shot` | `name`, `dur` (0.28) | cross-fades to another screenshot |
| `zoom` | `z`, `to` point, `dur` (0.9) | moves the camera: `z` 1 = whole screen, 1.3 to 1.6 for a panel, 2 for one row |
| `hl` | `box`, `until`, `pad` (6), `style` | blue outline round a box until `until` (default 1.2 s). `style`: none = outline, `soft` = light fill, `dim` = darkens everything else, `round` = circle |
| `cursor` | `xy` | shows the pointer at a point |
| `move` | `xy`, `dur` (0.6) | moves the pointer (needs an earlier `cursor`) |
| `click` | `xy` | click ripple at a point |
| `cursor_off` | | hides the pointer |
| `mask` | `box`, `until`, `fade` (0.35) | covers part of the screenshot in white until `until` (to reveal something later) |
| `file` | `name`, `kind` (`XLS`, `PDF`, `CSV`), `from` point, `to` point, `until` | a file chip that flies from `from` to `to` and disappears at `until` |
| `scan` | `from` (170), `to` (800), `dur` (2.2) | a blue reading band that sweeps down the table between two heights |
| `callout` | `lines` (1 to 3, up to 24 characters each), `underline_at`, optional `until` | darkens the window and shows a big statement. Without `until` it stays to the end of the scene |
| `diagram` | same fields as the `diagram` object below | covers the window with a flow diagram from `at` to the end of the scene |

In the tall layout the camera follows the highlights, pointer and zoom targets by itself, so one set of cues serves both layouts. Bullets and numbers of the side panel are not shown in the tall layout; the title is.

## `diagram`: a flow of 2 to 4 boxes

Wide: left to right. Tall: top to bottom. Not counted as a step.

```json
{ "type": "diagram", "text": "…", "title": "Where the entries go", "label": "How it works",
  "bullets": [ { "text": "Runs on your computer", "at": "w:through" } ],
  "diagram": {
    "heading": "Approved entries are posted to Tally as vouchers",
    "nodes": [ { "k": "FROM", "v": "AI Accountant", "s": "Approved entries", "logo": true },
               { "k": "THROUGH", "v": "Tally connector", "s": "On your computer" },
               { "k": "INTO", "v": "Tally", "s": "Your books" } ],
    "tags":  [ { "text": "Payment", "at": "w:payment" }, { "text": "Receipt", "at": "w:receipt" } ],
    "focus": [ { "node": 2, "at": "w:through", "until": "w:your" }, { "node": 3, "at": "w:books" } ],
    "closing": { "text": "Your books stay in Tally.", "at": "w:your" } } }
```

| Field | Notes |
|---|---|
| `title`, `label`, `bullets` | the side panel, as in a step. `label` replaces "STEP n OF N" (default "How it works"). |
| `heading` | one line above the boxes, up to 55 characters |
| `nodes` | 2 to 4. `k` small label (up to 12 characters), `v` name (up to 16; up to 15 with 4 boxes), `s` grey line (up to 22). `logo: true` puts the A-star before the name. |
| `tags` | optional, up to 3 black labels that travel from the first box to the last. Up to 10 characters each. |
| `focus` | optional: blue ring on box number `node` from `at`; with `until` it is a passing emphasis, without it the ring stays |
| `closing` | optional big statement under the boxes, up to 40 characters |

A `diagram` scene takes no `cues`. To show a diagram at the end of a step instead, use the `diagram` cue with the same fields (`heading`, `nodes`, `tags`, `focus`, `closing`).

## `outro`: recap and call to action

```json
{ "type": "outro", "text": "…",
  "recap": ["Upload", "Review", "Approve", "Sync"], "recap_at": ["w:upload", "w:review", "w:approve", "w:sync"],
  "question": { "text": "Still typing bank entries into Tally?", "at": "w:if+0.14" },
  "cta": { "text": "Try it with one statement.", "at": "w:try-0.06" },
  "url_at": "w:visit-0.02" }
```

| Field | Notes |
|---|---|
| `recap` | optional, up to 5 words joined by arrows (about 34 characters in all), one time each in `recap_at`. Shrinks and moves up when the question appears. |
| `question` | optional grey line, up to 44 characters |
| `cta` | required, the big line, up to 28 characters |
| `url_at` | when the site address appears (default 2 s after the call to action) |

## Shorts

```json
"shorts": [
  { "key": "K043", "from": 3, "to": 6, "headline": ["Bank statement to Tally", "in *four steps*"] },
  { "key": "K111", "from": 1, "to": 2, "headline": ["Bank statement to Tally:", "*three ways*"], "cta": "Try it with one statement." }
]
```

| Field | Notes |
|---|---|
| `from`, `to` | first and last scene number (from 1) of one unbroken run. Any scene type can start or end a Short. |
| `headline` | 1 or 2 lines that stay at the top for the whole Short. Up to 24 characters a line. |
| `cta` | optional text of the 2.6 s end card. Default: the outro's call to action. |
| other fields | `key`, `title`, `description`, `tags`, `task_keys`… are for the upload scripts; the page ignores them. |

A Short runs from 0.5 s before its first scene to 0.45 s after its last, plus the end card. Keep it under 3 minutes for YouTube; 20 to 75 seconds works best. The page keeps the bottom of the frame and the right edge clear for the Shorts buttons.

## Thumbnail

```json
"thumb": { "lines": ["Bank statement", "to Tally,", "*in minutes*"], "shot": "pres/s1/0106.jpg", "badge": "Step by step" }
```

`lines`: 1 to 3 lines, up to 16 characters each. `shot`: the picture in the circle, normally a presenter frame with a neutral, open-eyed face. `badge`: optional small label above the title.

## Commands

Run from the working folder (the one holding `comp.html` and `data.js`):

```bash
node render.js comp.html --info
```
```bash
node render.js comp.html --check
```
```bash
node render.js comp.html --check --query "mode=tall&short=0"
```
```bash
node render.js comp.html stills --times 5,33.2,84.6
```
```bash
node render.js comp.html frames
```
```bash
node render.js comp.html frames_s0 --query "mode=tall&short=0"
```
```bash
node render.js thumb.html out --thumb
```

- `--info` prints one JSON line with the timing (add `--query` for a Short's `T0`, `T1`, `TE`).
- `--check` is the gate. It plays the whole range, prints `CHECK scene=<n> t=<sec> <what>` for each problem and exits 1, or prints `CHECK ok` and exits 0. Run it for the wide layout and for every Short. It reports: text that runs off the frame or out of its box, text under the presenter, overlapping text, a side panel that is too long, text in the zone kept clear on Shorts, and missing images.
- Frames are written as `00000.jpg…`, numbered by the absolute frame (time × 30). A Short's first file is number `round(T0 × 30)`: give that to ffmpeg as `-start_number`. `--from` and `--to` (seconds) render part of the range; `--workers` (4) sets how many pages render in parallel.
- A spec mistake (unknown scene type or cue, a word anchor that is not spoken, an unknown box name, a missing required field) prints `SPEC ERRORS` with one line per mistake and exits 1, whatever the command.

## Rules that the spec cannot check

- Every claim on screen must be something the product screen shows. No rupee price.
- The test app's address never appears: do not put it in any text field, and do not use a screenshot that shows the browser's address bar.
- Indian English. No exclamation marks, no hype.
