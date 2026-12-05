#!/usr/bin/env python3
"""Build an Ettqan bilingual (English / Arabic) PMP practice exam page.

Usage:
    python scripts/build_exam.py questions.json output.html [--spq 90] [--lang en|ar]

questions.json:
{
  "title":    {"en": "People Domain Practice Exam", "ar": "اختبار مجال People"},
  "subtitle": {"en": "...", "ar": "..."},
  "domain":   {"en": "People", "ar": "People"},
  "secondsPerQuestion": 90,          # optional, default 90 (1 min 30 s per question)
  "defaultLang": "en",               # optional, language shown first
  "questions": [
    {"id": "Q1",
     "task":   {"en": "T2 – Manage conflicts", "ar": "T2 – إدارة النزاعات"},
     "answer": ["D"],                # or "D" or "A, C"
     "en": {"stem": "...", "options": {"A": "...", "B": "...", "C": "...", "D": "..."},
            "explanation": "...", "trap": "..."},
     "ar": {"stem": "...", "options": {"A": "...", "B": "...", "C": "...", "D": "..."},
            "explanation": "...", "trap": "..."}}
  ]
}

Timer = number of questions x secondsPerQuestion, one countdown for the whole exam.
The English block is required. If the Arabic block is missing, the Arabic view
shows the English text (a warning is printed).
"""
import base64, json, re, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE.parent / "assets" / "exam-template.html"
LOGO = HERE.parent / "assets" / "ettqan-logo.webp"
CHOOSE_EN = {2: "two", 3: "three"}


def norm_answer(a):
    if isinstance(a, str):
        a = re.findall(r"[A-F]", a.upper())
    return sorted({x.strip().upper() for x in a})


def normalize(q):
    """Accept the older single-language format (stem/options at top level)."""
    if "en" not in q and "stem" in q:
        q["en"] = {"stem": q.pop("stem"), "options": q.pop("options", {}),
                   "explanation": q.pop("explanation_en", q.pop("explanation", "")),
                   "trap": q.pop("trap_en", q.pop("trap", ""))}
    return q


def validate(data):
    errs, warns = [], []
    qs = data.get("questions") or []
    if not qs:
        errs.append("no questions")
    seen = set()
    for i, q in enumerate(qs, 1):
        normalize(q)
        tag = q.get("id", f"#{i}")
        en, ar = q.get("en"), q.get("ar")
        if not en or not en.get("stem"):
            errs.append(f"{tag}: missing English stem")
            continue
        keys = list((en.get("options") or {}).keys())
        if not (4 <= len(keys) <= 6):
            errs.append(f"{tag}: needs 4-6 options, has {len(keys)}")
        q["answer"] = norm_answer(q.get("answer", []))
        if not q["answer"]:
            errs.append(f"{tag}: missing answer")
        for a in q["answer"]:
            if a not in keys:
                errs.append(f"{tag}: answer {a} is not an option")
        n = len(q["answer"])
        if n > 1 and not re.search(r"choose\s+(%s|%d)" % (CHOOSE_EN.get(n, n), n), en["stem"], re.I):
            warns.append(f"{tag}: {n} answers but English stem lacks 'Choose {CHOOSE_EN.get(n, n)}'")
        if ar:
            akeys = list((ar.get("options") or {}).keys())
            if sorted(akeys) != sorted(keys):
                errs.append(f"{tag}: Arabic option letters {akeys} differ from English {keys}")
            if not ar.get("stem"):
                errs.append(f"{tag}: empty Arabic stem")
            if n > 1 and "اختر" not in ar.get("stem", ""):
                warns.append(f"{tag}: Arabic stem lacks 'اختر' instruction")
            if not ar.get("explanation"):
                warns.append(f"{tag}: no Arabic explanation")
        else:
            warns.append(f"{tag}: no Arabic version (Arabic view will show English)")
        if not en.get("explanation"):
            warns.append(f"{tag}: no English explanation")
        key = re.sub(r"\W+", " ", en["stem"].lower()).strip()
        if key in seen:
            errs.append(f"{tag}: duplicate stem in this exam")
        seen.add(key)
        lens = [len(v) for v in en.get("options", {}).values()]
        if lens and max(lens) > 2.2 * max(1, min(lens)):
            warns.append(f"{tag}: option lengths very uneven (longest may give the answer away)")
    singles = [q["answer"][0] for q in qs if len(q.get("answer", [])) == 1]
    if len(singles) >= 8:
        top, cnt = Counter(singles).most_common(1)[0]
        if cnt / len(singles) > 0.4:
            warns.append(f"answer key unbalanced: {top} is correct in {cnt}/{len(singles)} questions")
    return errs, warns, Counter(singles)


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    data = json.loads(src.read_text(encoding="utf-8"))
    if "--spq" in sys.argv:
        data["secondsPerQuestion"] = int(sys.argv[sys.argv.index("--spq") + 1])
    if "--lang" in sys.argv:
        data["defaultLang"] = sys.argv[sys.argv.index("--lang") + 1]
    data.setdefault("secondsPerQuestion", 90)
    errs, warns, dist = validate(data)
    for w in warns:
        print("WARN ", w)
    if errs:
        for e in errs:
            print("ERROR", e)
        sys.exit(2)
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    logo = "data:image/webp;base64," + base64.b64encode(LOGO.read_bytes()).decode()
    html = TEMPLATE.read_text(encoding="utf-8").replace("__LOGO__", logo).replace("__EXAM_JSON__", payload)
    out.write_text(html, encoding="utf-8")
    n, spq = len(data["questions"]), data["secondsPerQuestion"]
    total = n * spq
    print(f"OK  {n} questions · {spq}s each · total {total // 60} min {total % 60:02d} s")
    print(f"    answer distribution: {dict(sorted(dist.items()))}")
    print(f"    written: {out}")


if __name__ == "__main__":
    main()
