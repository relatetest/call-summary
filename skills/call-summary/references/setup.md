# Installing and updating transcribe (once per machine)

The skill carries no speech models of its own. It runs the open tool `transcribe` (https://github.com/relatetest/transcribe, MIT licence): GigaAM Multilingual-v2 for Russian and English plus a speaker model, on the processor, no graphics card needed. No account or token.

Ask the user before installing. Tell them: about 3 GB on disk (0.9 GB now, about 2 GB of model weights on the first transcription), about 5 GB of memory while it works. On Windows the installer also installs git, ffmpeg and uv through winget if they are missing, and accepts their licences.

## Install or update

The same commands do both. They take the installer of the latest release, save it to a temporary folder and run it; you can read the saved file before running it. It puts the tool into the folder `transcribe` in the home folder, or updates that folder.

Windows, PowerShell:

```powershell
$tag = (Invoke-RestMethod https://api.github.com/repos/relatetest/transcribe/releases/latest).tag_name
Invoke-RestMethod "https://raw.githubusercontent.com/relatetest/transcribe/$tag/install.ps1" -OutFile "$env:TEMP\transcribe-install.ps1"
powershell -NoProfile -ExecutionPolicy Bypass -File "$env:TEMP\transcribe-install.ps1"
```

macOS and Linux:

```bash
tag=$(curl -fsSL https://api.github.com/repos/relatetest/transcribe/releases/latest | sed -n 's/.*"tag_name": *"\([^"]*\)".*/\1/p')
curl -fsSL "https://raw.githubusercontent.com/relatetest/transcribe/$tag/install.sh" -o /tmp/transcribe-install.sh && bash /tmp/transcribe-install.sh
```

## Check

Windows:

```powershell
& "$HOME\transcribe\.venv\Scripts\transcribe.exe" --version
```

macOS and Linux: `~/transcribe/.venv/bin/transcribe --version`. It should answer with the version of the latest release.

## When something fails

- The installer says this window does not see a program it has just installed: open a new terminal and run the same commands again.
- Linux, or macOS without Homebrew: install git, ffmpeg and uv yourself first.
- The tool was installed in another folder before: add `-Dir "<that folder>"` to the last command (`--dir "<that folder>"` on macOS and Linux), and use that folder in place of `$HOME\transcribe` in SKILL.md's commands.
- `ffmpeg` not found during a run: install it and open a new terminal (the PATH is read when a terminal starts).
- The run stops for lack of memory: close heavy programs; the models need about 5 GB.
- The weights go to `~/.cache/gigaam` (speech) and to the Hugging Face cache (speakers; `HF_HOME` moves that one to another disk).

## Left over from the earlier version of this skill

Before 27.11.2026 the skill had its own environment, `~/.venvs/asr`, and two or three larger models in the Hugging Face cache (`Qwen3-ASR-1.7B-hf`, `granite-speech-5.0-2b`). This version uses neither. They can be deleted to free about 14 GB, only with the user's OK and only if nothing else on the machine uses them.

Checked on Windows 11. macOS and Linux were not tested.
