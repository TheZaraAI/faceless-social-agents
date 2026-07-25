# Per-Video Workflow — Faceless Voiceover Video

Do this every time you make a video. ~20–40 min once you're warmed up.

## Step 1 — Get the package from your producer agent (2 min)
- Open your LLM agent (already loaded with the producer prompt from
  [`video-producer-agent.md`](video-producer-agent.md)).
- Type the **topic** and the **format**, e.g.:
  > "Short, ~45s: the biggest myth in our industry"
  or just a topic (it defaults to a 45-sec Short).
- The agent returns: title options, hook, scene-by-scene script, b-roll search terms,
  on-screen text, HeyGen settings, and the description/tags.
- Pick a title. Tweak any line you don't love.

## Step 2 — Render the voiceover in HeyGen (10–15 min)
- Open HeyGen → **Create Video**.
- Select your **avatar** and the voice/pacing the agent recommended.
- Paste the **voiceover script** (scene by scene, or as one block).
- Set aspect ratio: **9:16 for Shorts, 16:9 for Long-form**.
- Turn on **captions** if you want burned-in text.
- Generate. Download the MP4.

## Step 3 — Grab b-roll from Pexels (5–10 min)
- For each scene, search Pexels with the agent's **search terms**.
- Download 1–2 clips per scene (vertical clips for Shorts when possible).
- Keep them short — you only need a few seconds each.

## Step 4 — Assemble (5–15 min)
- Easiest path: in **HeyGen**, drop the b-roll clips onto the timeline over the matching scenes,
  and add the **on-screen text** the agent gave you. Export.
- Or use any editor (CapCut is free and fast) if you want more control.
- Keep the avatar as a small corner insert OR full-screen for the hook, b-roll over the rest —
  that's the "faceless" look.

## Step 5 — Publish (5 min)
- Upload the MP4 to your channel.
- Paste the agent's **title**, **description** (fill in `[link]` and `[phone]`), and **tags**.
- Shorts: keep it vertical and under 60s; add `#Shorts` in the title or description.
- Add the **thumbnail** (Long-form) and post the **pinned comment**.
- Publish or schedule.

---

## Tips
- **Batch it:** ask the agent for "20 topic ideas," then knock out 3–4 videos in one sitting.
- **Repurpose:** every Short is also an Instagram Reel / TikTok — same file. Queue the
  companion text post with [`x-scheduler`](x-scheduler/).
- **Consistency beats perfection.** 2–3 posts/week, same style, is what grows a channel.
- Keep a simple log (topic · date posted · views) so you learn what lands.
