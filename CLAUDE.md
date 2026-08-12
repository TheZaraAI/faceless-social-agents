# faceless-social-agents — repo instructions

## Email retention: ARCHIVE, NEVER DELETE

**This rule is absolute and applies to every agent, skill, script, subagent, and
scheduled job that touches any mailbox. There are no exceptions and no "unless
it's obviously junk" carve-out.**

This repo has no email code today. The rule is stated here anyway so that any
agent working in this repo inherits it — including future agents that gain
mailbox access, and any agent kit added under `agents/`.

### The rule

When cleaning up, triaging, or processing an inbox:

- **Archive.** Take the message out of the inbox and leave it in the mail store,
  where it stays searchable forever.
- **Never trash, delete, or mark as spam.** Not "soft delete," not "move to
  Trash," not "it's just a newsletter."

If you believe something genuinely warrants deletion, **stop and ask first**.

### Why

Trash is a deletion queue, not a filing cabinet:

1. **Trashed mail vanishes from search.** Default Gmail search excludes Trash,
   so the mail reads as "gone" to anyone looking for it.
2. **Trash is permanently purged after 30 days.** Gmail and Outlook both do
   this on a rolling window. There is no recovery after that.

Archived mail has neither problem — it stays in All Mail, stays searchable, and
is never auto-purged. **Archiving costs nothing and loses nothing. Deleting is
irreversible.**

### How to archive

- **Gmail**: remove the `INBOX` label — `unlabel_thread(threadId, ["INBOX"])`.
  Never `trash_message`, `trash_thread`, or the `mark_*_spam` tools. Note that
  `trash_thread` trashes the whole thread, including your own sent replies.
- **Outlook / Microsoft 365**: move to the Archive folder. Never
  `outlook_batch_delete_messages` or `outlook_trash_thread`.

### Enforcement

These tools are hard-blocked in `.claude/settings.json` under
`permissions.deny`. If a call is denied, that is this rule working — do not
route around it with a shell command or a script.

### If you find mail already in Trash

Recover it: `untrash_thread(threadId)`, then
`unlabel_thread(threadId, ["INBOX"])` so it lands in the archive rather than
re-flooding the inbox. Report what you recovered.
