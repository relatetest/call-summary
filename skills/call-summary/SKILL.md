---
name: call-summary
description: >-
  Transcribe a call, meeting, interview or voice message on this computer (speakers and timecodes, with the local
  transcribe tool), translate it, and write a plain-language summary for colleagues that holds only what was said. Use it
  whenever someone gives a recording (mp4, mov, mkv, webm, m4a, mp3, wav, ogg, opus, flac) or a path to one and wants its
  words or its content, in any language and wording: «расшифруй», «транскрибируй», «переведи голосовое», «что было на
  созвоне», «о чём говорили», «сделай сводку по звонку», "transcribe", "what was said", "summarize this call". Also to
  redo or fix an earlier transcript or summary, and to update this skill or its tool («обнови call-summary»). Use it
  instead of Whisper or any cloud speech service. Not for cutting, converting or editing audio or video.
---

# Call summary

Turns a recording of a conversation into things people can rely on: a transcript with speakers and timecodes, a translation into the reader's language when the call was in another one, and a summary for colleagues who were not on the call. Everything runs on the user's machine.

The summary is the part people read, and it is where things go wrong. A colleague reads it as "this is what the client said". So it holds only what was said on the call: no comparison with a brief, no recommendations, no plans the call did not mention. Mixing the agent's own reading into the retelling is the failure this skill exists to prevent: write the summary and its conclusions only from the conversation and its transcript.

If the user asks only for a transcript, stop after step 4 and report (step 10). Answer in the user's language.

## Files and tools

`<skill>` is this skill's folder, the one that holds this SKILL.md. Speech goes through the open tool `transcribe`, installed once per machine. `<transcribe>` and `<py>` are its command and its Python:

| | Windows (PowerShell: put `&` before the quoted path) | macOS, Linux |
|---|---|---|
| `<transcribe>` | `$HOME\transcribe\.venv\Scripts\transcribe.exe` | `~/transcribe/.venv/bin/transcribe` |
| `<py>` | `$HOME\transcribe\.venv\Scripts\python.exe` | `~/transcribe/.venv/bin/python` |

- `scripts/frames.py`: contact sheets of a video call, to see who presents and what is on screen.
- `scripts/check_text.py`: finds banned signs and stock phrases in a summary.
- `references/setup.md`: installing and updating the tool.
- `references/summary.md`: the summary's shape, with right and wrong examples (read it before writing the summary).
- `references/writing.md`: how to write it so it reads like a person wrote it (read it with summary.md).

## The route

### 1. Understand the request
From the request and the conversation, work out: the recording's path; which side "we" are (our team or the client), so our questions can be marked as ours; the names of people and products likely to be said, with their right spelling; the reader's language (the user's, by default); where to save the results (a folder the user names, or a new folder next to the recording; never inside a shared or synced folder such as Dropbox without asking, since a write there reaches other people). Ask only for what cannot be inferred.

### 2. Keep it private
Call recordings and their contents are usually confidential. Process them locally. Do not upload the recording, the transcript or the summary anywhere (cloud speech services, web tools, artifacts, chats) unless the user says so for this recording. Do not copy or move the original file; the tool reads it where it is.

### 3. Check the tool
```
<transcribe> --version
```
It should answer `transcribe 1.0.0` or newer. If the command is not there, or the version starts with 0, follow `references/setup.md`: it says what to tell the user and get their OK for before installing.

### 4. Transcribe
```
<transcribe> "<recording>" --out "<out>/transcript"
```
- `--out` is a folder: the tool writes its two files into it. `<out>` is the folder you chose in step 1; everything this skill makes goes inside it.
- The only arguments are the recording and `--out`. There is no language option and no list of terms: do not add them.
- It reads Russian and English, also mixed in one recording. For any other language say that the tool does not read it, and do not switch to another tool or a cloud service without asking.
- Run anything longer than a minute in the background, or with a timeout of 10 minutes or more. On a fast desktop a 12-minute recording took 83 seconds; a laptop is slower. It needs about 5 GB of memory. The first run downloads about 2 GB of models.
- Exit code 0: done. 1: failed, and the message says what to do. 2: wrong arguments.

The result is `transcript.md` (for reading) and `transcript.json`: every piece with `start`, `end`, `speaker`, `text` and `raw`. `raw` is the same model's plain reading without punctuation. Voices are labelled S1, S2… by first appearance; `S?` means no voice was assigned.

### 5. Look at the screen (video only)
```
<py> -I <skill>/scripts/frames.py "<recording>" "<out>/frames"
```
A sheet's file name gives the span it covers; its frames run left to right, top to bottom, one every 10 seconds from the span's start, with no time printed on them. Look at the sheets to learn who is presenting (the name on the shared-screen tile), what was shown when, and when the screen changed. For small text, take full-size stills by adding `--at 05:30 12:04`. The screen tells you what was shown, not what was said: use it to place the talk and to check how a name is spelled, and do not put on-screen details into the summary as if someone said them.

### 6. Name the speakers
The model does not know names. Give S1, S2… a name only on evidence: someone introduces themselves, someone is addressed by name ("thanks, Alex"), or the screen ties a name to that voice (the presenter's tile, or a name caption shown while that person talks). Otherwise describe the person by side ("человек от клиента", "наш второй участник", "ведущий"). Check the labels by content too: one person is sometimes split into two labels, and two people of one team are sometimes merged. When the recording has more or fewer people than the user said, go by what you hear and see, and say so in the report. Say which name rests on what.

### 7. Read the transcript critically
Read it all before writing anything. One model made the text, nobody listened to it, and nothing marks its mistakes, so finding them is your job:

- Names, brands, numbers, dates and a "not" that changes the meaning are the risky words. Short replies and talk over each other can come out as something else entirely.
- A sentence that does not fit the talk around it is suspect. Compare `text` with `raw` for that piece: the formatted reading sometimes drops a word that `raw` has. When the two agree they can still both be wrong, since one model made both.
- A name or product written by ear (it often comes out as an ordinary word that sounds like it): write the right spelling in your translation and summary only when the user, the request or the screen gives that spelling and the context leaves no doubt which one is meant. List those replacements in your report. Leave the tool's files as they are.
- Where you are not sure, do not quote: retell carefully or mark the place `[?]`, and keep its timecode. `[?]` is for places that look doubtful: they do not fit the talk, `text` and `raw` differ in words, a number has no unit or a name appears nowhere else and nothing confirms it. A name or a number that reads cleanly needs no mark, but when it is one a reader will act on or repeat (a date, a price, a deadline, a key figure) and it was said once, list it with its timecode in the report to be checked by ear.

You cannot listen; nobody has, unless the user says so: say that in the report.

### 8. Translate (when the call is in another language than the reader's)
Write `<out>/transcript_<lang>.md` in the reader's language: the whole call, the same timecodes and the same S1, S2 labels (with a short list at the top saying who each is and what that rests on), nothing summarized or smoothed, product, interface and company names left as they are, unclear places kept as `[?]`, quotes from a video or song played on the call marked as such. Translate in parts of a few minutes each so nothing is dropped, then check that the last timecode of the translation matches the original.

### 9. Write the summary
Read `references/summary.md` and `references/writing.md` first, then write `<out>/summary_<lang>.md`. In short: the call retold in order, topic by topic, who said what, our questions marked as ours; then what the other side wants, in their words; then what was left open on the call. For a recording we took no part in (an interview, a podcast, somebody else's meeting) the last two sections change: see summary.md. Nothing from outside the call. Full enough that a colleague who missed the call loses nothing that matters, and plain enough to read once.

Then run `<py> -I -X utf8 <skill>/scripts/check_text.py "<out>/summary_<lang>.md"` and fix what it finds. Read the summary once more against the transcript: every sentence must point to a moment of the call.

### 10. Report
Tell the user, in a few sentences: where the files are; that one model made the transcript and nobody checked it by ear; the doubtful places that matter, with timecodes, so they can listen to them; which names rest on weak evidence and which spellings you replaced; anything the call left unclear. Do not paste the whole transcript or summary into chat unless asked; do not publish it.

## When the user asks for more
- "Short version": keep the three sections, cut the retelling to one or two sentences per topic, keep every item of the other two sections.
- "Compare with the brief", "what does this mean for us", "your recommendations": that is analysis, not the summary. Write it as a separate file or a clearly titled separate section ("Наш разбор, не слова клиента"), and only when asked.
- A fix to the transcript after someone listened: correct the line in `transcript.md` and that piece's `text` in `transcript.json`, then the translation and summary where they use it. Say in the summary's accuracy note which places were checked by ear. Running the tool again on the same folder overwrites such fixes.
- "Update call-summary" («обнови call-summary»): only when the user asks, read https://raw.githubusercontent.com/relatetest/call-summary/main/INSTALL.md and follow it with the user's OK: it updates this skill and the tool. "Update transcribe" alone: `references/setup.md`.
