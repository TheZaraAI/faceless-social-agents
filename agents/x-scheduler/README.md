# x-scheduler

Minimal X (Twitter) posting agent: keep a JSON queue of drafted posts and flush them on your schedule (manually, via cron, or from another agent).

## Setup

```bash
pip install tweepy
cp ../../.env.example .env   # fill in your X API keys
python3 x_scheduler.py test
```

## Commands

```
python3 x_scheduler.py test          # verify credentials
python3 x_scheduler.py post 'text'   # post immediately
python3 x_scheduler.py add 'text'    # add to queue
python3 x_scheduler.py queue         # show queue
python3 x_scheduler.py next          # post next pending
python3 x_scheduler.py all           # post all pending
```

The queue lives in `x_post_queue.json` (gitignored — see `x_post_queue.example.json` for the shape). Pair it with a cron job (`x_scheduler.py next` every morning) for a drip schedule, or have your LLM producer agent write posts straight into the queue.
