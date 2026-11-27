"""Find what makes a summary read as machine-written or breaks the team's text rules (references/writing.md): signs not
on a keyboard, lists of bold labels, stock phrases. Any Python 3, no packages.

    python check_text.py summary_ru.md            # findings with line numbers; exit 1 when there are any
    python check_text.py --text "Это не просто созвон, а ..."

It does not judge content: whether every sentence comes from the call is checked by reading against the transcript.
"""
import argparse
import re
import sys

SIGNS = {
    "«": "ёлочки: plain double quotes", "»": "ёлочки: plain double quotes", "“": "curly quote", "”": "curly quote",
    "‘": "curly quote", "’": "curly quote", "—": "long dash: a comma or a period", "–": "short dash: a hyphen for ranges",
    "…": "ellipsis sign: three periods or nothing", "→": "arrow: words", "←": "arrow: words", "·": "middle dot: a comma or a period",
    "✓": "tick mark", "✔": "tick mark",
}
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿]")
BOLD_LABEL = re.compile(r"^\s*(?:[-*]\s+|\d+\.\s+)?\*\*[^*\n]{1,60}?:?\*\*\s*:?\s+\S")
PHRASES = [
    (r"\bне просто\b[^.]{0,80}?,\s*а\b", "contrast formula: say the second part"),
    (r"\bявля(?:ется|ются|лся|лась)\b", "канцелярит: «это» or drop it"),
    (r"\bданн(?:ый|ая|ое|ые|ого|ой|ом|ым|ых)\b", "канцелярит: «этот»"),
    (r"\bв рамках\b", "канцелярит: «в», «для»"),
    (r"\bс целью\b", "канцелярит: «чтобы»"),
    (r"\bосуществ\w*", "канцелярит: the real verb"),
    (r"\bподводя итог\w*", "stock wrap-up: drop it"),
    (r"\bважно отметить\b|\bстоит отметить\b|\bследует отметить\b", "stock phrase: drop it"),
    (r"\bдавайте разбер[её]мся\b", "stock opener: drop it"),
    (r"\bнадеюсь, это поможет\b", "chat residue: drop it"),
    (r"\bиграет (?:ключевую|важную) роль\b", "stock phrase: say what happens"),
    (r"\bбыло (?:отмечено|принято решение|предложено)\b", "who said it? name the person"),
    (r"\b(?:delve|leverage|utili[sz]e|crucial|pivotal|seamless|robust|showcase|underscore)\w*", "model vocabulary: the plain word"),
    (r"\bnot (?:just|only)\b[^.]{0,80}?\bbut\b", "contrast formula: say the second part"),
    (r"\bI hope this helps\b|\bin conclusion\b|\bit is important to note\b", "stock phrase: drop it"),
]


def check(text):
    out = []
    fence = False
    for n, line in enumerate(text.splitlines(), 1):
        if line.strip().startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        plain = re.sub(r"`[^`]*`", "", line)  # code spans (paths, commands) are not prose
        for ch, why in SIGNS.items():
            if ch in plain:
                out.append((n, ch, why))
        for m in EMOJI.finditer(plain):
            out.append((n, m.group(0), "emoji"))
        if BOLD_LABEL.search(plain):
            out.append((n, plain.strip()[:40], "a bold label with a colon: write a sentence or a plain list item"))
        for pat, why in PHRASES:
            for m in re.finditer(pat, plain, re.I):
                out.append((n, m.group(0)[:40], why))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file", nargs="?")
    ap.add_argument("--text")
    a = ap.parse_args()
    if sys.stdout.encoding and sys.stdout.encoding.lower() not in ("utf-8", "utf8"):
        sys.stdout.reconfigure(encoding="utf-8")
    text = a.text if a.text is not None else open(a.file, encoding="utf-8").read()
    found = check(text)
    for n, what, why in found:
        print("line %d: %s  (%s)" % (n, what, why))
    print("%d findings" % len(found))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
