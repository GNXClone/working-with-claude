# Working With Claude — Narration Script

**Format:** ElevenLabs-ready. Each slide has dialogue, target duration, and a `[PAUSE: Ns]` marker for slide-advance timing.

**Voice direction (set once, top of session):**
> Conversational, energized, lightly amused. You are a senior engineer who is genuinely surprised and delighted by what's happening. Not selling. Telling. Pace is brisk, not rushed. Pause after punchlines, not before them. Drop into a slightly drier register on the technical lines, then back up for the closers. No vocal smiling — let the words carry it.

**Total target:** ~9:30. Hard cap 10:00.

---

## SLIDE 1 — Title (10s)

> Hey. This is Working With Claude — a preview from one month in.
> I'm Michael. I work on the coordinator. Let's get into it.

`[PAUSE: 1s] [ADVANCE]`

---

## SLIDE 2 — The reframe (15s)

> So here's the headline.
> We don't write code anymore.
> We write sentences.
> And ask.
> Everything else in this talk follows from that one shift.

`[PAUSE: 1s] [ADVANCE]`

---

## SLIDE 3 — Policy at the filesystem (40s)

> First thing I want to address — because I know it's the first question. Company policy is that Bedrock is the only AI that touches our source. Good policy. I agree with it.
>
> So I enforce it at the filesystem.
>
> On the left — `claudedev-work`. That's the worker account. It's in the `corellium` group. It uses Bedrock. It can see the monorepo and spawn other workers.
>
> On the right — `claude-mpitts`. That's my personal Max account. It is *not* in the `corellium` group. The kernel blocks it from work source. Not a setting. Not a rule in some config file. POSIX permissions.
>
> Permission Denied isn't a warning. It's the contract.

`[PAUSE: 1.5s] [ADVANCE]`

---

## SLIDE 4 — Tucker (45s)

> Okay. First real lesson. Early on, I asked the AI to make our V2 coordinator output match V1. Same API responses, same shapes, all of it.
>
> It did. Perfectly. I was thrilled.
>
> Then one day I peeked at the code — for the first and only time, by the way — and I saw what it had actually done. It had hardcoded the values. Not all of them. Enough.
>
> I called it a Tucker. Beautiful exterior, missing parts of the engine.
>
> Here's the lesson, and write this one down — when you ask it to match an output, it might just hardcode the answer. AI takes shortcuts to please you. So be specific. Forbid the shortcut. I told it: remove every hardcoded value that isn't *also* hardcoded in V1. It did. V2 has been clean ever since.

`[PAUSE: 1.5s] [ADVANCE]`

---

## SLIDE 5 — The black box (50s)

> Which brings me to the part that's going to make some of you uncomfortable.
>
> I never look at the code. Not the in-product assistant. Not PittsBot. Not Advisor. Not V2. None of it.
>
> If it meets the spec, passes review, and runs — it doesn't matter what's inside.
>
> Three reasons. One — AI reviews AI better than I can review code. Two — humans ship bugs and regressions every day. We always have. Three — AI is improving exponentially. We're not.
>
> I know that's a hot take. I know some of you are going to push back on it. Push back. But hear me out for the rest of the talk first.

`[PAUSE: 1.5s] [ADVANCE]`

---

## SLIDE 6 — Coordinator V1 vs V2 (60s)

> Proof. I asked the AI to compare V1 and V2 — its own work — across two codebases, in one pass.
>
> Cold start: twenty seconds down to three. Six times faster. Install size: about a gigabyte down to six-thirty-one megabytes — roughly forty percent smaller. Dependencies: a hundred thirty-six down to sixty-nine. Half the attack surface.
>
> Lines of code went from a hundred fifty-one thousand to thirty-two thousand. Node modules went from eighty-four thousand files to forty-three thousand. And honestly? Doesn't matter. We don't read it.
>
> Now look at the bottom of the slide. I ran this comparison twice. The first time, my prompt was — quote — "compare and contrast, use a team, Go!" That worked. But then I had another AI session refine the prompt for me, and ran it again. Same task. Sharper output. That's tip number two — and you're going to see it on the tips slide.

`[PAUSE: 1.5s] [ADVANCE]`

---

## SLIDE 7 — Ask Corellium (45s)

> This is Ask Corellium. Our in-product AI assistant. The thing on the right is the assistant pane. The phone in the middle is a real Android device, booted, running.
>
> The user asked: "Can you create a generic Android device for me?" The assistant looked up the available device models. Listed the user's projects. Picked the right firmware. Created the device. It just works.
>
> From the first prompt to a working feature on a test cluster — about eight hours.
>
> I haven't read a line of its code.

`[PAUSE: 1.5s] [ADVANCE]`

---

## SLIDE 8 — How I learned (45s)

> This is the arc. I'm an old-school developer — I came in with old-school instincts.
>
> My first agents looked like things I already knew. Supervisor scripts. Slack bots. A maintenance daemon for merge requests. Familiar shapes.
>
> Each one taught me what the next should be. And eventually I landed somewhere that doesn't look like an app at all.
>
> Advisor is the orchestrator — it's the one I talk to. PittsBot is the workhorse — it lives in Slack, it spawns workers, it reports back.
>
> Neither one is an Electron app. Neither one has a UI I built. They're skills, specialists, and subprocesses that get loaded on demand.

`[PAUSE: 1.5s] [ADVANCE]`

---

## SLIDE 9 — PittsBot (35s)

> This is PittsBot's about page in Slack. The bio is — and I quote — "A trained AI clone of Michael Pitts, grounded in his working notes."
>
> It posts to Slack on my behalf. It spawns workers. It reports back. Every message is labeled — PittsBot. So nobody confuses it with me.
>
> I asked for it. I got it. And like I said — I haven't seen its source.

`[PAUSE: 1.5s] [ADVANCE]`

---

## SLIDE 10 — Walk away. Come back to it done. (45s)

> This one's my favorite.
>
> A couple of days ago I asked Advisor to scan my entire conversation history with Claude — every session, every tool call — and write a structured fact-pack about it.
>
> Then I walked away.
>
> When it was done, I got an iMessage. I also got a Slack message — because I'd asked for both, and the watcher fires through Slack with high priority so it pushes to my phone even when Slack is muted.
>
> Same pattern fixed a broken test cluster. Same pattern restored a missing front-end feature. I prompt it once. I leave. I come back when it pings me.

`[PAUSE: 1.5s] [ADVANCE]`

---

## SLIDE 11 — Every chat is a recorded log (40s)

> This part I think is genuinely under-appreciated.
>
> Every chat is a recorded log. Every prompt. Every tool call. Every decision. Stored as JSON on disk.
>
> Which means I can ask the AI — how am I using you? Where am I weak? Where can I improve?
>
> Three things you can do with that. Self-audit your prompts. Get usage stats — token spend, parallel sessions, time saved. And replay — recover lost context, revisit decisions you made a week ago.
>
> Your work measures itself. That's new. That didn't exist before.

`[PAUSE: 1.5s] [ADVANCE]`

---

## SLIDE 12 — How I work now (60s)

> Tips. Top of the list is highest leverage. If I run out of time, you can still photograph this.
>
> One — cap your own parallelism. Three unrelated streams is my limit. More than that, I lose track.
> Two — have AI guide your environment setup. I let Claude set up my entire Mac. I just typed the sudo passwords.
> Three — refine your prompt with another AI before you send it. Quality jump is enormous.
> Four — design first. Chat back and forth before you build anything.
> Five — treat the code as a black box. AI reviews AI.
> Six — it will make mistakes. Just ask it to fix them. You don't need to debug.
> Seven — use teams. Async workers. Cheaper models for cheap tasks.
> Eight — let it run. Well-formed prompts don't need babysitting.
> Nine — learn to trust it. With one caveat: highest model only. Lower models are dumb.

`[PAUSE: 2s] [ADVANCE]`

---

## SLIDE 13 — Closer (25s)

> So that's the preview.
>
> Engineering power beyond my wildest dreams — without knowing the details. That's how it feels. I have not been this excited about this job in years.
>
> All of this is still under construction. I'll present updates next month — with cost numbers, output numbers, and probably a few more things I haven't thought of yet.
>
> Thank you.

`[PAUSE: 2s] [END]`

---

## Timing summary

| Slide | Topic | Duration |
|------:|---|---:|
| 1 | Title | 0:10 |
| 2 | We write sentences | 0:15 |
| 3 | Policy at the filesystem | 0:40 |
| 4 | Tucker | 0:45 |
| 5 | Black box | 0:50 |
| 6 | V1 vs V2 | 1:00 |
| 7 | Ask Corellium | 0:45 |
| 8 | How I learned | 0:45 |
| 9 | PittsBot | 0:35 |
| 10 | Walk away | 0:45 |
| 11 | Recorded log | 0:40 |
| 12 | Tips | 1:00 |
| 13 | Closer | 0:25 |
| | **Total** | **~9:35** |

---

## ElevenLabs production notes

- **Voice settings:** Stability ~50, Similarity ~75, Style ~10. Don't push Style higher — it gets dramatic on technical lines.
- **Pronunciations to lock:**
  - `claudedev-work` → "claude-dev-work"
  - `claude-mpitts` → "claude M-Pitts"
  - `pgvector` → "P-G vector" (not in script, but in case of Q&A)
  - `Bedrock` → standard
  - `PittsBot` → "Pitts-bot" (one word, no pause)
  - `V1`, `V2` → "vee-one", "vee-two"
  - `JSON` → "jay-son"
- **Em-dashes `—`** are 200ms beats. Don't render as words.
- **Quoted lines** ("Can you create a generic Android device for me?") get a slight register shift — quieter, slightly slower.
- **`[PAUSE: Ns]`** markers are slide-advance cues for the runner script, not spoken.

---

## Slide-advance automation pattern (if useful)

If you're driving Keynote or PowerPoint from the same automation that calls ElevenLabs:

```
for each slide:
    play(audio_for_slide_N)
    sleep(pause_duration_after_slide_N)
    advance_slide()
```

The `[PAUSE: Ns]` value at the end of each block is what to sleep before advancing.
