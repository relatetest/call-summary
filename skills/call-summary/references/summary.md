# The summary: shape and rules

Who reads it: colleagues who were not on the call and will act on it. They need to know what was said, by whom, what the other side wants, and what is still open. They will treat every sentence as something said on the call, so the summary contains nothing else.

## Where it comes from
Only the recording and its transcript. Every sentence must point to a moment of the call; keep the timecodes in mind while writing (they need not be printed).

Not in the summary, even when true and useful:
- comparison with a brief, a ticket, a previous call or a document ("в брифе было наоборот");
- our recommendations, plans or decisions ("я бы сделал так", "давайте целиться в пятницу", "решение за вами");
- conclusions nobody said ("значит, старый дизайн им не нужен", "задачи сайта: найти, забронировать, оплатить");
- details seen on the screen but not spoken, presented as speech;
- what we already have or did ("такой макет у нас уже есть").

If the user wants any of that, it goes into a separate file or a separate section titled as ours (for example "Наш разбор, не слова клиента"), and only when asked.

## Shape (Russian; the same in another language)

```
# <Тема>: созвон <с кем> <дата>

<Кто был на созвоне и кто что показывал, одна-две фразы.> Всё ниже взято только из записи созвона и её расшифровки.

## Что было на созвоне

<Разговор по порядку, одна тема на абзац. Кто что сказал и показал. Наши вопросы помечены как наши: "Мы спросили, ... Она ответила: ...". Обещания и сроки с тем, кто их дал.>

## Что <собеседник> хочет от <работы>

<Список. Только то, о чём другая сторона попросила или с чем согласилась, её словами. Если это было наше предложение, а она согласилась, так и написано.>

## Что осталось открытым после созвона

<Список. Только то, что осталось открытым на самом созвоне: кто что пришлёт, на что не ответили, что договорились решить позже.>
```

The title takes the date and the other side only from what the user said, what was said on the call, or the file and the screen. If none gives the date, leave it out; say in your report where it came from. The title is the one place where something only seen on screen may stand, because it names the recording and claims nothing anyone said.

## When we were not on the call

An interview, a podcast, somebody else's meeting: nobody asked "our" questions and nobody wants anything from us. Keep the first section as it is, name the people by their roles ("ведущий", "гость"), and change the other two:

- "Что <гость> говорит о <теме>": a list of the main claims in the speaker's own sense, each with who made it. It replaces "Что <собеседник> хочет". Claims stay claims ("по его словам"): do not present them as checked facts.
- "Что осталось без ответа": only questions that were asked and not answered, or things the speakers put off. When there is nothing of the kind, drop the section.

## Detailed version

A detailed version for the person who asked (not for the team) may add short quotes in the original language and one closing paragraph "Насколько это точно": the transcript is machine-made by one model, nobody listened to it, which places are doubtful (with timecodes), which names were spelled from the screen or the request, which word is uncertain and therefore left out.

## Length
Full enough that someone who missed the call loses nothing that matters: every topic of the call gets its paragraph, with who said it. Plain enough to read once: one idea per sentence, no repeated points, no background the call did not give. It goes wrong in two ways: too heavy, and nobody reads it; cut to a one-screen list, and what happened is lost. The shape above sits between them: a full retelling in plain sentences, then two short lists.

## Quotes
Use them rarely: where the exact words matter (a deadline, a yes or no, a phrase the client will be held to). Short, in plain double quotes, in the original language, with a translation right after if the reader needs it. Quote only words you have no doubt about: they fit the talk around them and `text` and `raw` agree. That is still not proof, since one model made both, so give the user the timecode of each quote to check by ear before it goes further. Otherwise retell without quotes or mark `[?]`.

## Examples

All of them are invented: a site for a bicycle rental.

Wrong (adds the agent's reading and the brief):
> Анимация не нужна. В брифе было написано наоборот, но созвон позже, поэтому идём за созвоном.

Right (what was said, with whose question it was):
> Мы спросили, нужна ли на главной анимация. Мария ответила: нет, без анимации.

Wrong (a conclusion nobody said):
> Задачи сайта: найти велосипед, забронировать его и оплатить.

Right (their words about the audience):
> Мария пересказала руководителя: сайт открывают прямо на улице, с телефона, когда нужно быстро взять велосипед.

Wrong (an open item from our side, not from the call):
> От клиента нужны фотографии пунктов проката и тексты.

Right (left open on the call):
> Мария может прислать фотографии пунктов проката.

Wrong (a list of bold labels, telegraphic):
> **Тон:** спокойный. **Анимация:** нет. **Срок:** 20.04.

Right (sentences):
> Сайт нужен к 20 апреля, самое позднее к 22-му.
