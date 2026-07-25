"""Minimal X (Twitter) posting agent.

Queue posts, post the next one, or flush the whole queue.
Credentials come from a .env file next to this script (or the environment).
Usage: python3 x_scheduler.py [test|post|add|queue|next|all]
"""

import json
import os
import sys
from datetime import datetime

import tweepy

HERE = os.path.dirname(os.path.abspath(__file__))
ENV_FILE = os.path.join(HERE, ".env")
QUEUE_FILE = os.path.join(HERE, "x_post_queue.json")

_env = dict(os.environ)
if os.path.exists(ENV_FILE):
    for _line in open(ENV_FILE):
        _line = _line.strip()
        if "=" in _line and not _line.startswith("#"):
            _k, _v = _line.split("=", 1)
            _env.setdefault(_k.strip(), _v.strip())

API_KEY = _env.get("X_API_KEY")
API_SECRET = _env.get("X_API_SECRET")
ACCESS_TOKEN = _env.get("X_ACCESS_TOKEN")
ACCESS_TOKEN_SECRET = _env.get("X_ACCESS_TOKEN_SECRET")


def get_client():
    """Get authenticated X API v2 client."""
    return tweepy.Client(
        consumer_key=API_KEY,
        consumer_secret=API_SECRET,
        access_token=ACCESS_TOKEN,
        access_token_secret=ACCESS_TOKEN_SECRET,
    )


def test_connection():
    """Verify API credentials work."""
    client = get_client()
    me = client.get_me(user_auth=True)
    if me.data:
        print(f"Connected to X as: @{me.data.username} ({me.data.name})")
        return True
    print("Failed to connect. Check your API keys.")
    return False


def post_tweet(text):
    """Post a tweet immediately."""
    client = get_client()
    response = client.create_tweet(text=text)
    tweet_id = response.data["id"]
    print(f"Posted! Tweet ID: {tweet_id}")
    print(f"URL: https://x.com/i/status/{tweet_id}")
    return tweet_id


def load_queue():
    try:
        with open(QUEUE_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save_queue(queue):
    with open(QUEUE_FILE, "w") as f:
        json.dump(queue, f, indent=2)


def add_to_queue(text, scheduled_time=None):
    queue = load_queue()
    queue.append(
        {
            "text": text,
            "scheduled_time": scheduled_time,
            "created_at": datetime.now().isoformat(),
            "status": "pending",
        }
    )
    save_queue(queue)
    print(f"Added to queue (position {len(queue)}): {text[:60]}...")


def show_queue():
    queue = load_queue()
    if not queue:
        print("Queue is empty.")
        return
    print(f"\n{'=' * 60}")
    print(f"POST QUEUE ({len(queue)} posts)")
    print(f"{'=' * 60}")
    for i, post in enumerate(queue, 1):
        status = post.get("status", "pending")
        scheduled = post.get("scheduled_time", "not scheduled")
        print(f"\n{i}. [{status.upper()}] Scheduled: {scheduled}")
        print(f"   {post['text'][:100]}")
    print()


def post_next():
    """Post the next pending item from the queue."""
    queue = load_queue()
    for post in queue:
        if post["status"] == "pending":
            print(f"Posting: {post['text'][:60]}...")
            try:
                tweet_id = post_tweet(post["text"])
                post["status"] = "posted"
                post["posted_at"] = datetime.now().isoformat()
                post["tweet_id"] = tweet_id
            except Exception as e:
                print(f"Error posting: {e}")
                post["status"] = "failed"
                post["error"] = str(e)
            save_queue(queue)
            return
    print("No pending posts in queue.")


def post_all_pending():
    """Post all pending items from the queue."""
    queue = load_queue()
    posted = 0
    for post in queue:
        if post["status"] == "pending":
            print(f"Posting: {post['text'][:60]}...")
            try:
                tweet_id = post_tweet(post["text"])
                post["status"] = "posted"
                post["posted_at"] = datetime.now().isoformat()
                post["tweet_id"] = tweet_id
                posted += 1
            except Exception as e:
                print(f"Error: {e}")
                post["status"] = "failed"
                post["error"] = str(e)
    save_queue(queue)
    print(f"\nPosted {posted} tweets.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python3 x_scheduler.py test          — Test connection")
        print("  python3 x_scheduler.py post 'text'   — Post immediately")
        print("  python3 x_scheduler.py add 'text'    — Add to queue")
        print("  python3 x_scheduler.py queue         — Show queue")
        print("  python3 x_scheduler.py next          — Post next from queue")
        print("  python3 x_scheduler.py all           — Post all pending")
        sys.exit(0)

    cmd = sys.argv[1]

    if cmd == "test":
        test_connection()
    elif cmd == "post" and len(sys.argv) > 2:
        post_tweet(sys.argv[2])
    elif cmd == "add" and len(sys.argv) > 2:
        add_to_queue(sys.argv[2])
    elif cmd == "queue":
        show_queue()
    elif cmd == "next":
        post_next()
    elif cmd == "all":
        post_all_pending()
    else:
        print(f"Unknown command: {cmd}")
