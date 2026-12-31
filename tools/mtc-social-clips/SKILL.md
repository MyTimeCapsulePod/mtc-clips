---
name: mtc-social-clips
description: Make branded, captioned 9:16 My Time Capsule podcast clips from Zoom recordings and save them as Buffer drafts for Instagram, Facebook and X. Use whenever someone asks for an MTC clip, reel, social video or Buffer post for an episode.
---

# My Time Capsule social clips

My Time Capsule is a weekly podcast hosted by Michael Fenton Stevens (no hyphen in his name) and produced by his son John Fenton-Stevens. Guests choose five things for a time capsule: four to keep and one to bury forever. These rules cover turning a short moment from a Zoom interview into a branded vertical clip, then preparing the posts in Buffer.

## Before you start

- **Episode number:** look it up in the Google Sheet "MTC - Guests". Unpublished episodes aren't in the RSS feed, so don't use the feed for this. Never edit that sheet without checking with John first.
- **Approval:** save everything to Buffer as **drafts only**. Never schedule or post until the person you're working with has approved the drafts and given times.
- **Old drafts:** when you make a new version, delete the older Buffer drafts it replaces and keep only the latest.

## Finding the moment

Use the episode's transcript with word timings (for example from OpusClip) and the Zoom audio to search; this is much cheaper than watching video. Download the full Zoom video only once a moment is chosen. If asked for laughs, look for jokes and funny exchanges in the text, and be honest if there is no real laughter, offering the best candidates. Real laughter shows up as `LAUGHTER` tags in a base.en transcript and as loud non-transcribed bursts in a 100 ms energy envelope of the audio; confirm by looking at frames (both faces laughing). Funny "laughs" moments are often the guest/Mike banter about marriage, family or daily life, not the five things (which are spoilers). Aim for 35 to 60 seconds with a hook at the start.

## Second Dig look (layout H)

Dig clips alternate between two looks so two posts in a row never look the same. Look 1 is navy (layout A, or G when stacked). Look 2 is layout H with `--dig --dig-look pink`: dusty pink (#CAA3B8) background, navy wordmark and frame, rounded video frame, navy name box and button with light grey text, blue "THE DIG!" tag and "DIG EP. NN" pill, captions in a two-line box under the video, yellow only for the highlighted word. (`--dig-look blue` and `grey` also exist but weren't chosen.) First Dig clip of an episode uses Look 1, the next uses Look 2.

## Captions never cover faces

In the single-video layouts (A and D) the video window is shorter and the captions sit in a box beneath it, two lines at most (the font shrinks if a chunk would wrap to three). Never put captions over a face. In stacked layouts (E, G) they are two lines of text (no box, soft shadow) centred on the divide between the two videos, so they only overlap the bottom edge of the guest and the top edge of Mike. Mike's framing varies by recording (sometimes lots of wall above his head, sometimes his head near the top), so always look at a few frames and, if a face is touched, nudge the window crop or shrink the text.

## The Dig

The Dig is the Friday companion show. Its clips use the same designs in the colours of The Dig artwork (`assets/artwork-dig.png`): add `--dig` (layouts A and G) for a navy background (#0D1118), blue (#0558CE) pills, light pink (#CAA3B8) name box and button, darker pink (#D94E53) thin lines, shovel-yellow (#FBC45F) only for the highlighted caption word, light grey (#E6E7E9) text, the Dig artwork tile, a blue "THE DIG!" tag under the wordmark and a "DIG EP. NN" pill. Rules specific to The Dig:
- Use the recording of the **guest and Mike**, not the Mike and John session.
- Dig episodes are numbered separately from main episodes (Ep. 27 exists in both), so say "The Dig Ep. NN" in captions and link with `https://mytimecapsulepodcast.com/episodes.html?q=the%20dig%20-%20ep.%20NN`, not `?q=NN`.
- The guest session folder usually has separate audio tracks per person. Transcribe each track on its own (this gives you who said what), level each with loudnorm, mix them with amix, and mux that mix over the clip instead of using the video's own audio.
- If the Zoom video is in active-speaker view (one frame cutting between speakers), it can't be stacked: use layout A with `--dig`.

## Choosing the section

**Rules for THE DIG clips only (John, 10 Dec 2026; they do not apply to main-episode clips):** (1) on The Dig the guest's keep/bury items are NOT spoilers (they chose them on their earlier episode, so people already know); the only thing never to reveal in a Dig clip or its caption is where the guest wants the capsule buried. (2) Zoom link glitches ("you glitched out", "can you hear me") are cut from the finished Dig episode, so never use a Dig moment that contains one.

**Guest-led clips (John, 21 Dec 2026, standing rule):** the clip must be mainly the guest talking, not Mike. A short Mike question or reaction at the start or end is fine (e.g. Mike's one-line question, then jump-cut straight to the guest's answer); a moment where Mike does most of the talking (his own story, a long set-up) is not, however funny. Check each candidate by the speaker split (separate Zoom tracks) before choosing; if the best moment is Mike-led, pick another or cut his lines down.

**No spoilers on main-episode clips (John, 1 Dec 2026):** never choose a moment that reveals what a guest chooses to keep or bury, or (on The Dig) where they decide to bury their capsule. That reveal is what the full episode is for. A clip about the five-things *format*, or a story around it that stops short of the answer, is fine; a clip where the guest says what they would bury is not. Check the transcript for the reveal before choosing, and never put the answer in a caption either. (Ep. 616's "assumption" clip was kept as an exception because John liked it; don't treat it as precedent.)

Always take the clip from the main bulk of the conversation, never the first or last few minutes, which are often cut from the finished episode. Check the transcript for swearing and avoid it.

## The video

Every clip is 1080×1920 (9:16), H.264 MP4. The same video goes to all three platforms.

### Brand
- Forest green `#355C45`, teal `#22B1AB`, orange `#FEA634`, warm off-white "paper" `#F2EEE6`.
- Orange backgrounds always take green `#355C45` text, never light text.
- The wordmark is "MY TIME CAPSULE" in a heavy, rounded serif, dark (`#1f1f1f`) or green depending on the background.
- Captions use a heavy rounded sans (Poppins ExtraBold or similar).
- No wavy lines or decorative bands. Don't borrow the artwork's hills as a stripe.
- The podcast artwork (`assets/artwork.jpg`, 1500×1500) is included with this skill.

### Elements on every clip
- **Captions:** big, white with a soft dark shadow, over the video. Each word turns orange as it is spoken, karaoke style. Get word timings by transcribing the clip's audio, then check the spellings of names against the episode title.
- **Guest name box:** fitted to the text, rounded corners, top left of the guest's video. The name is in capitals, with a short description beneath it, for example "DAME EVELYN GLENNIE / World-renowned percussionist". Mike never gets a name box.
- **Episode pill:** a teal rounded pill with paper-coloured text, "EP. 616", in the top right of the guest's video.
- **Button:** a rounded button reading "Full episode out now", 680×100 px, centred, sitting just below the video at about y 1400–1560.
- **Safe zones:** keep the bottom ~400 px free of anything important, and keep the right-hand edge in the lower half clear. Instagram puts its caption text and like, comment and share buttons there.

### Layouts (first clip of an episode: cream background)
- **Cream header (layouts D and E):** at the top left, the artwork as a 190 px tile, tilted about −3°, with a 6 px white border and a soft shadow. "MY TIME CAPSULE" sits beside it in black, about 64 px.
- **Layout E** is for side-by-side recordings, which is the default from now on. The background is paper `#F2EEE6`, with the cream header at the top. The guest's video fills the full width from y 250 to about y 828, with Mike's video directly below it to about y 1410. The captions sit in a dark, semi-transparent rounded box near the top of Mike's panel.
- **Layout D** is for single-camera recordings that cut between speakers. The background is paper, with the wordmark at the top. One full-width video runs from y 260 to y 1340, with the captions near the bottom of it.
- On the first clip, the guest name box is orange with green text and the button is green with paper-coloured text.

### Second and later clips for the same episode
These need to look different from the first clip, so people don't scroll past thinking they've already seen it. The first clip uses the cream look, then later clips alternate **Look A → Look B → Look A…** so no two posts in a row look the same.

- **Look A (green):**
  - Deep green `#355C45` background.
  - At the top left, the artwork as a 210 px tile, tilted about −3°, with a 6 px paper border and a soft shadow. "MY TIME CAPSULE" sits beside it in paper colour, about 64 px. Nothing else goes at the top.
  - Full-width video from about y 310 to y 1350, with thin 6 px orange lines above and below.
  - Orange name box with green text.
  - Orange button with green text.
- **Look B (orange):**
  - Orange `#FEA634` background, with a green wordmark centred at the top (about 84 px).
  - The video is inset 60 px from each side, in a frame with rounded corners (about 40 px) and an 8 px green edge, from about y 270 to y 1280.
  - Green name box with paper-coloured name and orange description.
  - The artwork as a 240 px badge, tilted about −4°, with a 7 px green border, overlapping the frame's **bottom-left** corner. Never put it on the right, where Instagram's buttons sit.
  - Green button with paper-coloured text, placed to the right of the badge.

### Building it: use `scripts/make_clip.py`
The skill includes the script that draws all four looks. The fonts are in `fonts/` (open licence) and the artwork is in `assets/`, so always use the script rather than redrawing the layouts by hand. It needs ffmpeg and Pillow, plus `pip install faster-whisper` for the captions.

```
python3 scripts/make_clip.py --video zoom.mp4 --start 12:03 --end 12:55 \
  --layout E --guest "Dame Evelyn Glennie" --desc "World-renowned percussionist" \
  --ep 616 --out evelyn-timpani.mp4
```

- `--layout`: D, E, A, B, G or J, following the rules above. **J is Look B (orange) with the guest on top and Mike below** (same stacked crops as E/G): use it for an orange clip when both speakers should be on screen. **G is Look A (green) with the guest on top and Mike below**, for second clips of side-by-side recordings (use `--guest-crop 0:180:640:360 --mike-crop 640:180:640:360` for a 1280×720 Zoom gallery view with black bars). Look B is a single video unless Mike talks a lot, then use J.
- `--start` / `--end`: where the moment sits in the recording.
- The first run transcribes the clip and saves `<out>.words.json`. Read it and fix any misheard words, especially names. Then run the same command again with `--words <out>.words.json`.
- **Layout E:** by default the guest is the left half of a side-by-side recording and Mike is the right half. Use `--guest-side right` to swap them, or give exact areas with `--guest-crop x:y:w:h` and `--mike-crop x:y:w:h`.
- **Layouts D, A and B:** `--guest-crop x:y:w:h` picks which part of the recording to show. Leave it out to use the whole frame.
- **Chin-safe guest crop (John, 27 Dec 2026, standing rule):** in the stacked layouts (E, G, J) the seam captions sit over the bottom of the guest window, so a guest who leans forward or sits low in their Zoom tile gets their chin and mouth covered. Check this on a contact sheet of the guest's tile before rendering. If the chin is low in the tile (below about 60% of tile height), use a lower crop such as `--guest-crop 0:228:640:274` instead of `0:196:640:274` (Melvyn Hayes, Ep. 620) and accept a slightly trimmed top of the hair. Look at frames from the start, middle and end of the clip to confirm the chin and mouth are clear of the captions.
- **Levelling Mike (layouts E and G):** Mike's Zoom audio is usually far quieter than the guest's. Pass `--mike-ranges` with the seconds, counted from the start of the clip, where Mike speaks (for example `--mike-ranges 25.6-40`; get them from the transcript timings). The script boosts him by 14 dB there (`--mike-gain` to change it), limits peaks and levels the whole clip to about -16 LUFS. Check afterwards that both speakers measure about the same average level with ffmpeg's volumedetect.
- **Ending:** end the clip on the last wanted word. Trim off any stray trailing word of Mike's (a tell-tale "and and"), then transcribe the last two seconds of the finished file to confirm.
- **First frame:** the very first frame is what people see before a post plays, so it must show the full layout with the video in place, never a black window. The script pads the start for this. Always extract frame 0 with `ffmpeg -i clip.mp4 -vf select=eq(n\,0) -frames:v 1 f0.jpg`, look at it, and fix it before uploading if the video is missing.
- **Checking:** pull a still or two with ffmpeg and look at them before uploading. Check that faces aren't cut off and the captions read correctly.

## The posts (Buffer)

Use three channels: Instagram (Reel, shared to feed), the Facebook page "My Time Capsule" (Reel), and X @fentonstevens, which is Mike's account and has the biggest following. Times are Europe/London.

**Captions must match what is said in the clip.** Re-read the clip's final transcript before writing them, and never state anything the guest didn't say or imply.

**Every caption on every platform includes the episode number**, for example "Ep. 616".

- **Instagram:** replace names with @handles, with no brackets and without repeating the name: the guest's handle, @mikefentonstevens, and anyone else mentioned. Find handles on official websites. End with "Link in bio", because links in Instagram captions aren't clickable. Add a few hashtags, such as #MyTimeCapsule and the guest's name. **Collaborators (John, 31 Dec 2026, standing rule):** always set them yourself when creating or editing the Instagram post, with `metadata.instagram.collaborators` (usernames without @, up to 5, automatic scheduling only): `mikefentonstevens` plus the guest's handle. Only use a guest handle that is confirmed (official site, agent or John); if there isn't one, add Mike only and say so in the notification. When editing, send `type: reel`, `shouldShareToFeed: true` and the full collaborator list, and check the returned post shows them.
- **Facebook:** use plain names, no @tags. Include the episode link (below). Add a few hashtags.
- **X:** replace names with @handles. **Never start the post with an @**, because X then treats it as a reply that only mutual followers see. Lead with a word or an emoji. Mention @MyTCpod. Include the episode link. Keep the whole post under 280 characters; a link counts as 23.
- **Episode link (Facebook and X):** `https://mytimecapsulepodcast.com/episodes.html?q=NNN`. You can write it before release, because it works once the episode is out.

**Timing:** episodes go live at 00:02 on Mondays, so "out now" is safe all of release day. Stagger the platforms on release day: Facebook 12:30, X 14:00, Instagram 18:00. Instagram followers are most active from 18:00 to 21:00 on Sundays, Mondays and Wednesdays.

**Re-made clips:** give each new version a new filename (v2, v3) so Buffer fetches the new file instead of a cached copy, and remove the superseded file from the repo.

**Video link for Buffer:** Buffer needs a public, direct link to the MP4. The clips are stored in the GitHub repo `MyTimeCapsulePod/mtc-clips` under `clips/`, and the link takes the form `https://raw.githubusercontent.com/MyTimeCapsulePod/mtc-clips/main/clips/<file>.mp4`. If you can't upload there, give the person the MP4 and ask them to attach it to the drafts in Buffer themselves.


## Lessons from Dig Ep. 28 (Rosie Holt)

- **Tail:** end every clip at least 0.5 s after the last wanted word. make_clip.py fades the audio out over the last 0.3 s, so a clip that ends right on the word loses it. Check by transcribing the last 3 seconds and looking at the energy of the final second.
- **Rebuilding an active-speaker Dig clip:** use `scripts/build_active_speaker_source.py` (keeps jump cuts, levels and gates each person's track, writes an assembled video with the mixed audio) then run make_clip.py on it with `--layout A --dig`. Transcribe each track with `scripts/transcribe_track.py` first.
- **Don't drop quiet or long words:** gating by word windows must keep stretched words, and short replies from Mike ("Yes. I know. Oh God.") must stay audible and captioned. Re-read the final clip transcript against what John expects before sending.
- **Name box:** layout A keeps the guest's name box on screen even when the active-speaker video cuts to Mike. This is a known limitation, John hasn't minded it.
- **Dropbox files:** get recordings with the Dropbox connector's download_link (temporary link, curl it straight away, ~15 min). Don't use the saved app refresh token; the permission check blocks it.
- **GitHub repo access:** in a new chat the clips repo is NOT attached with write access. Call add_repo for MyTimeCapsulePod/mtc-clips with access "push" at the start of any clip job (John approves), then clone or push. Without it, pushes get a 403 and Buffer can't be given a video link.
- **Captions (John's chosen style for The Dig, Nov 2026):** keep them generic and exciting rather than quoting the clip: an emoji opener, "<Guest> is back on The Dig!", a line on what the episode covers taken from the episode description (e.g. revisits her old time capsule and says where she wants it buried), "Plus Mike and John dig into your emails and voice memos", then "The Dig Ep. NN, out now." Say "Mike and John", never "his producer son John". Facebook uses plain names and the episode link; X uses @handles (emoji first, @MyTCpod, link); Instagram uses @handles and "Link in bio".
- **Handles:** Rosie Holt Instagram @rosieisaholt, X @RosieisaHolt (John supplied them). The guest's Instagram handle is also in the Ep. description John and Claude write (search past chats "episode description").
- **Same-day edits:** to change a scheduled post's video or caption use edit_post with assets/text only (omit mode and dueAt so the time stays).

## Instagram safe zones (all layouts, from 29 Nov 2026)
Instagram's profile grid shows a 3:4 centre crop of the 9:16 clip (y 240-1680 of 1920); the opened reel's account/audio overlay covers about the top 250 px and its caption area the bottom ~350 px; the reel icon sits top right and the view count bottom left of each grid tile. make_clip.py therefore keeps everything between y 262 and 1560: compact header (artwork tile + wordmark + THE DIG! tag) at y 270, video window from y ~460, caption box ~1222, button ~1456. Nothing in the top-right or bottom-left corners. Choose the Instagram grid cover with `thumbnailOffset` (ms) on the IG video asset. **Rule (John, 1 Dec 2026): the cover frame must show the GUEST, never Mike.** In active-speaker (single-frame) clips the video cuts between speakers, so don't guess: extract the frame at the chosen offset (`ffmpeg -ss <s> -i clip.mp4 -frames:v 1 f.png`), look at it, and make sure the guest is on screen with their mouth/face clear (not mid-blink), the name box visible and nothing cropped by the 3:4 grid. Always set `thumbnailOffset` explicitly (never leave it unset, which gives frame 0).

## Weekly programme and posting guide (from 29 Nov 2026)
Source: John's "My Time Capsule – Social Posting Guide" (claude.ai artifact 8cWyw7BUTRmTQLFfw3XXzq). Rules below are the working version; the guide has the evidence.

### Buffer limits (checked 29 Nov 2026)
Free plan = 3 channels, **10 scheduled posts per channel** (11 across the three channels were scheduled without error, so it is not a total of 10). Drafts do not count. Never schedule more than ~7 days ahead; before scheduling, count each channel's `scheduled` posts with list_posts and stop (leave the rest as drafts and tell John) if a channel already has 9. Sent posts free their slot.

### Weekly cadence (one clip a day in release week, spread over five days)
| Day | Post | Made by |
|---|---|---|
| Sat (before release) | optional 15–30 s "guess who's next" teaser for the following Monday's guest, or John's personal post (he supplies the idea; never invent one) | Monday task / John |
| Mon (release) | clip 1: strongest hook | Saturday task |
| Tue | clip 2: different angle (cream->green look change) | Saturday task |
| Wed | clip 3: funny, self-contained | Monday task |
| Thu | clip 4: topical tie-in (current show, book, tour, award) or a nostalgic story; never what they bury or keep | Monday task |
| Fri | The Dig release clip | Wednesday task |
| Sun | second Dig clip | Wednesday task |
A clip that is doing well can be re-posted later as a re-cut; never post the same clip twice, and never three clips of the same anecdote in a row.
Looks: no two consecutive days alike. Main show: cream (D/E), green (A/G), orange (B), cream. Dig: navy (A/G), pink (H), navy.

### Slots (Europe/London) and the lunchtime-vs-6pm test
Facebook 12:30 and X 14:00 every post. Instagram: **even ISO week = 12:30, odd ISO week = 18:00** (ISO week 49 = 30 Nov 2026 -> 18:00; week 50 -> 12:30; and so on). Dig Friday/Sunday follow the same Instagram rule. Tag nothing about the test in the caption; it is recorded in the log.

### Choosing the moment (rank in this order)
1. A surprising claim or story the guest tells, understandable by someone who has never heard of them. 2. A topical tie-in (current show, book, tour, news, award). 3. Nostalgia (loved show, place, memory). 4. A funny self-contained exchange. 5. Our own format (the five things, four to keep and one to bury), only as a story around the choice, never the reveal itself (see No spoilers). Use OpusClip scores only to shortlist, choose by reading the transcript. Length 60–90 s for main clips (35–60 minimum if the moment is short, and say so); 15–40 s only for teasers. **The first 3 seconds must carry the strongest line**: start on the story, not a greeting; check frame 0 and the first caption.

### Captions
**The video already shows the moment, so the caption must not retell or describe it** (John, 1 Dec 2026: captions that said what was happening on screen were rejected as confusing). Give the viewer what the video can't: a hook that makes them stop (a question to the audience works well, e.g. "Has a live caption ever got you hilariously wrong?"), who the guest is and which episode, and the link. Don't give away what the guest chooses to bury or keep.
Order: hook line first (a question or teaser, not a summary of the clip), then one line of context with the guest tagged, then the link line. Never open with "Episode X is out now" or write an "out now" card. 0–2 hashtags per post (alternate 0, 1 and 2 so the hashtag test has data; Table Manners uses none). Episode number in every caption; FB and X carry the episode link, Instagram says "Link in bio". Re-read the clip's final transcript and quote only what is said (fix ASR slips such as "death" for "deaf" by ear/context and tell John about any line you are unsure of).

### Tags (apply to every post with tagIds)
guest clip 6b0c38c6fdca5b4894d6b46f, teaser 6b0c38c6ccd886702800b189, personal 6b0c38c6f3fb6202563c43ba, milestone 6b0c38c7f3fb6202563c43ef, announcement 6b0c38c77409e3e8628425aa, the dig 6b0c38c73e3c740122bb54d4 (add "the dig" as well as "guest clip" on Dig clips).

### Scheduling rule for the automated tasks
John has asked for the weekly programme to run itself: each production task schedules the posts it makes straight away at the slots above (FB, X and IG), never in the past (if a slot has passed use the next sensible one), and then sends John one notification listing every post and time so he can veto or edit in Buffer. Set the Instagram collaborators (Mike and the guest) yourself on every Instagram post; John no longer adds them by hand, so don't remind him to. The notification only mentions collaborators if a guest's handle couldn't be confirmed. If something is wrong (recording missing, moment not in the finished episode, a channel at 9 scheduled posts) leave drafts and notify.

### Log and monthly review
`tools/mtc-social-clips/post-log.csv` in this repo holds one row per sent post (columns in its header). The Monday "Social log" task appends rows for posts sent 7+ days ago using list_posts with includeMetrics, and on the first Monday of each month sends John the top 3 and bottom 3 posts by reach and one thing to change next month. Judge X only on posts sent through Buffer.

## Dig Ep. 29 lessons (2 Dec 2026)
- `scripts/assemble_dig_clip.py NAME START END [cutA-cutB ...]` builds an active-speaker Dig clip source from one guest track (paths at the top of the script): word-window jump cuts, gated + loudnorm -18 audio, 0.6 s silent tail after the last word, extra `a-b` source-second cuts for dead air found with `ffmpeg silencedetect` (word gaps are unreliable, whisper stretches words over pauses). Then run make_clip.py on the assembled mp4 with `--start 0 --end <duration>`, fix names in the words json (compare small.en with medium.en), re-run with `--words`.
- Check who is on screen with a thumbnail strip every 2-3 s; Zoom cuts to Mike's laughing face while the guest speaks. Pick the Instagram cover from a frame where the guest is on screen and the caption box is not empty.
- Dropbox download links are single use and expire in 15 minutes: download each file once, straight away.
- If a guest's X handle can't be found, use their plain name on X rather than guessing.

### Lesson: keep the OTHER speaker's laughter and sound (Dig Ep. 29 v2, 2 Dec 2026)
- Never gate in only the guest's track. When the video cuts to Mike (or a laugh/"Yes."), his audio must be there too, or the clip sounds like it cuts out. John spotted this on the first Ep. 29 clips.
- Use `scripts/assemble_dig_clip_with_both_speakers.py`: it finds sound bursts on each person's own Zoom track (Mike's track is very quiet, about -66 dB threshold), keeps them (so a punchline laugh is not jump-cut away), lifts each of Mike's bursts to a clear level and mixes them under the guest at -18.
- Whisper does not caption laughs or Mike's one-word "Yes." - leave those uncaptioned.

### Standing rules from John (2 Dec 2026)
- Always keep the other speaker's laughter and sound in every clip (see the lesson above).
- Aim for about 40-50 seconds per clip. This is a target, not a strict limit: go longer when the moment is worth it (e.g. a story that needs its punchline), but don't let a clip drift to 75+ seconds when a natural earlier ending exists.
