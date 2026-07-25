# faceless-social-agents

**Bare-bones agent kits for running faceless social media content** — an AI "producer" agent that turns a topic into a complete, ready-to-render video package, a repeatable per-video workflow, and a simple X (Twitter) post scheduler.

Built by **TheZaraAI**. This is the template version: no credentials, no client data — every business-specific value is a `[BRACKETED]` placeholder you fill in.

```
  Topic ──► PRODUCER AGENT (LLM prompt) ──► script + b-roll list + title/description/tags
                                             │
                         ┌───────────────────┴───────────────────┐
                         ▼                                        ▼
                  AVATAR VOICEOVER (HeyGen)              STOCK B-ROLL (Pexels)
                         └───────────────────┬───────────────────┘
                                             ▼
                                    assemble ──► YouTube / Shorts / Reels / TikTok
                                             │
                                             ▼
                                  X SCHEDULER (queue + post)
```

## What's in this repo

| Path | What it is |
|---|---|
| [`agents/video-producer-agent.md`](agents/video-producer-agent.md) | The producer agent prompt. Paste into any LLM (Grok, Claude, ChatGPT) once — it becomes your faceless-video producer. Fill in the `[BRACKETS]` first. |
| [`agents/per-video-workflow.md`](agents/per-video-workflow.md) | The 5-step routine to produce each video (~20–40 min once warmed up). |
| [`agents/x-scheduler/`](agents/x-scheduler/) | Minimal Python X/Twitter posting agent: queue posts, post next, post all. Credentials via `.env` only. |
| [`.env.example`](.env.example) | Every env var the X scheduler needs. Copy to `.env` (gitignored) and fill in. |

## Quickstart

1. **Producer agent** — open `agents/video-producer-agent.md`, replace every `[BRACKET]` with your business's values, paste into your LLM of choice as system/custom instructions. Give it a topic; it returns the full video package.
2. **Per-video workflow** — follow `agents/per-video-workflow.md` each time: agent package → HeyGen render → Pexels b-roll → assemble → publish.
3. **X scheduler** —
   ```bash
   cd agents/x-scheduler
   cp ../../.env.example .env   # fill in your X API keys
   pip install tweepy
   python3 x_scheduler.py test  # verify connection
   python3 x_scheduler.py add "First queued post"
   python3 x_scheduler.py next  # post it
   ```

## Accounts you'll need

| Tool | What it does | Cost |
|---|---|---|
| **An LLM** (Grok / Claude / ChatGPT) | Writes the script + all assets from a topic | free–$20/mo |
| **HeyGen** | Renders a talking-avatar voiceover from your 45-sec consent clip | from ~$24/mo |
| **Pexels** | Free stock video/photos for b-roll | free |
| **YouTube** | Where the videos publish | free |
| **X developer account** | API keys for the scheduler | free tier works |

## Want the fully-automated version?

This repo is the **manual/agent-driven** flow — no code needed except the X scheduler. For the API-driven pipeline (script → HeyGen API → assembly → YouTube upload, end to end), see our companion repo: [`faceless-video-starter-kit`](https://github.com/TheZaraAI/faceless-video-starter-kit).

## Rules of the road

- Keep it **faceless-friendly**: stock b-roll + avatar voiceover + on-screen text. No original footage required.
- Stay factually safe for your niche: no medical/financial guarantees, no "cure/guaranteed" claims.
- **Never commit `.env`** or any credentials — the `.gitignore` here already excludes them.

---

© TheZaraAI — template provided as-is; adapt freely for your own business.
