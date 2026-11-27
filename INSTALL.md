# call-summary: установка и обновление

Эта инструкция для ИИ-агента с доступом к терминалу на компьютере пользователя (Claude Code, Codex, Cursor). Пользователь просит установить или обновить call-summary по этой инструкции.

Что получится. Скилл call-summary расшифровывает записи созвонов и голосовых на компьютере пользователя, переводит их и пишет сводку для команды. Агент берёт его сам, когда просят расшифровать запись или рассказать, что было на созвоне. Речь распознаёт открытый инструмент transcribe. Аккаунты и токены не нужны.

Репозиторий: https://github.com/relatetest/call-summary. Шаги одни и те же для первой установки и для обновления. Если шаг не удался, остановись и покажи пользователю текст ошибки.

## Шаг 0. Согласие

Скажи пользователю, что будет: поставятся или обновятся скилл call-summary и инструмент transcribe. Нужно около 3 ГБ на диске (0,9 ГБ сразу и около 2 ГБ весов моделей при первой расшифровке) и около 5 ГБ памяти во время расшифровки. На Windows установщик transcribe сам поставит недостающие git, ffmpeg и uv через winget и примет их лицензионные соглашения. Продолжай после согласия.

## Шаг 1. Скачать последний релиз скилла

Windows, PowerShell:

```powershell
$tag = (Invoke-RestMethod https://api.github.com/repos/relatetest/call-summary/releases/latest).tag_name
$work = Join-Path $env:TEMP "call-summary-$tag-$(Get-Random)"
New-Item -ItemType Directory -Path $work | Out-Null
Invoke-WebRequest "https://github.com/relatetest/call-summary/archive/refs/tags/$tag.zip" -OutFile "$work\source.zip" -UseBasicParsing
Expand-Archive "$work\source.zip" -DestinationPath $work
$new = Join-Path (Get-ChildItem $work -Directory | Select-Object -First 1).FullName "skills\call-summary"
"$tag -> $new"
```

macOS и Linux:

```bash
tag=$(curl -fsSL https://api.github.com/repos/relatetest/call-summary/releases/latest | sed -n 's/.*"tag_name": *"\([^"]*\)".*/\1/p')
work=$(mktemp -d) && curl -fsSL "https://github.com/relatetest/call-summary/archive/refs/tags/$tag.tar.gz" | tar xz -C "$work"
new=$(echo "$work"/*/skills/call-summary); echo "$tag -> $new"
```

Дальше `<new>` означает эту скачанную папку.

## Шаг 2. Инструмент расшифровки

Открой `<new>/references/setup.md` и сделай по разделу «Install or update», потом проверь версию по разделу «Check».

## Шаг 3. Папка скилла

Скопируй папку `<new>` целиком:

- для Claude Code в `~/.claude/skills/call-summary` (Windows: `%USERPROFILE%\.claude\skills\call-summary`);
- для Codex (и приложения ChatGPT на компьютере) и для Cursor в `~/.agents/skills/call-summary`.

Ставь в те папки, чьими агентами пользователь пользуется; если не знаешь, спроси.

Если папка `call-summary` там уже есть, это прежняя версия. Сначала перенеси её целиком вон из папок со скиллами, например в `~/skills-disabled/call-summary_<сегодняшняя дата>`, и только потом копируй новую. Не удаляй её и не оставляй под другим именем внутри папки со скиллами: она всё равно загрузится. Если одна из этих двух папок является ссылкой на другую, замени содержимое настоящей папки, ссылку не трогай.

Если пользователь что-то менял в прежней версии (свои правила сводки), покажи ему различия и спроси, переносить ли их.

## Шаг 4. Убрать то, что спорит за те же запросы

Посмотри в тех же папках со скиллами, нет ли другого скилла про расшифровку: `transcribe` или скилла на Whisper. Назови найденные и спроси, отключить ли их. Если да, перенеси папку целиком в `~/skills-disabled/`. Ничего не удаляй.

## Шаг 5. Проверка

Windows, PowerShell (вместо `<skill>` путь, куда ты скопировал скилл):

```powershell
& "$HOME\transcribe\.venv\Scripts\transcribe.exe" --version
& "$HOME\transcribe\.venv\Scripts\python.exe" -I -X utf8 "<skill>\scripts\check_text.py" --text "Проверка."
```

macOS и Linux: те же команды с `~/transcribe/.venv/bin/transcribe` и `~/transcribe/.venv/bin/python`.

Первая отвечает номером версии, вторая строкой `0 findings`.

## Шаг 6. Сказать пользователю

- Какая версия скилла поставлена, куда, что отключено или перенесено.
- Что нужно открыть новый чат; если скилла не видно, перезапустить агента.
- Попробовать можно фразой «расшифруй <путь к записи> и сделай сводку».
- Что при первой расшифровке скачаются веса моделей, около 2 ГБ.
- Что языки только русский и английский.
- Что обновить потом можно фразой «обнови call-summary».
- Если от прежней версии остались `~/.venvs/asr` и большие модели, скажи, сколько места можно освободить (раздел «Left over» в setup.md). Удаляй только с его согласия.
