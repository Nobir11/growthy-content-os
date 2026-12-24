---
name: scheduler
description: Schedule and verify content across platforms in the Growthy Content OS. Use for queue management, slot checking, publish verification, and avoiding duplicates or rate limits.
---

# Scheduler — Growthy Content OS

Original system by Nobir Hossen. Scheduling is a trust system:
what is queued, what is live, and what failed must be provable.

## Core Principle
Check the live account first. Records describe intent, the
platform queue describes truth.

## Inputs Required
- Approved asset: final copy, media, caption, cover, CTA.
- Platform, account, and intended date and time with timezone.
- Approval status. Unapproved content never enters a queue.
- Existing queue state, checked live before adding anything.

## Workflow
1. Open the platform's own scheduled list or official connector.
2. Record current queue count, dates, and any cap warnings.
3. Confirm the target slot is genuinely empty.
4. Schedule one asset, then read back the queue entry.
5. Verify copy, media, cover, and time match the approved version.
6. Log asset, platform, slot, and verification receipt.
7. Repeat per asset. Schedule in waves when caps are near.
8. After publish time, verify live on the profile or timeline.
9. Add author comments or pinned comments where the plan requires.
10. Report scheduled, published, failed, and blocked separately.

## Platform Notes
- Threads: respect the scheduled cap, space posts, vary gaps.
- Instagram: check app schedule first, empty slots only, no guessing.
- LinkedIn: confirm photo/design and caption before scheduling.
- X: sustainable cadence, verify queue after each batch.
- Shorts/TikTok/Facebook: verify cover, caption, and visibility.
- Use official connectors where available before browser routes.

## Rules
- Never cancel a pre-existing scheduled post to make room.
- Never publish two posts back-to-back on the same platform.
- Stop immediately at any rate limit, refusal, or account warning.
- Never claim scheduled or live without a read-back receipt.
- Timezone is Asia/Dhaka unless the brief states otherwise.
- Duplicate check by hook and media before every schedule action.
- Failed items are logged honestly, never silently retried blind.
- Few tabs only. One platform session at a time where possible.

## Failure Handling
- Rate limit: stop, log exact message, resume next window.
- Slot taken: move to next verified empty slot, report the change.
- Media rejected: fix format or size, re-verify, then reschedule.
- Session signed out: stop and request sign-in, never guess state.
- Duplicate found: remove only the duplicate you created, log it.

## Output Format
```
Platform / Account:
Queue before (count + dates):
Asset scheduled:
Slot (date, time, timezone):
Read-back verified: yes/no + evidence
Queue after (count):
Publish verification plan:
Failures / blockers:
```

## QA Checklist
- [ ] Live queue checked before scheduling, cap respected.
- [ ] Slot verified empty, duplicate check passed.
- [ ] Copy, media, cover, and time read back exactly.
- [ ] Log updated with receipt for every asset.
- [ ] Publish-time verification and author comment planned.
