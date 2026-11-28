"""Қосымшаны 100% статикалық сайтқа (docs/ папкасына) жинау скрипті.
GitHub Pages, Cloudflare Pages немесе Netlify Drop арқылы тегін 24/7 хостингке арналған."""

from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path

from app import prepare_question_for_client
from data import get_all_questions, get_cheatsheet

BASE_DIR = Path(__file__).resolve().parent
DOCS_DIR = BASE_DIR / "docs"


def file_hash(path: Path) -> str:
    return hashlib.sha1(path.read_bytes()).hexdigest()[:8]


def main() -> None:
    DOCS_DIR.mkdir(exist_ok=True)

    questions = [prepare_question_for_client(q) for q in get_all_questions()]
    cheatsheet = get_cheatsheet()

    bundle = {
        "total": len(questions),
        "questions": questions,
        "cheatsheet": cheatsheet,
    }
    with open(DOCS_DIR / "data.json", "w", encoding="utf-8") as f:
        json.dump(bundle, f, ensure_ascii=False)

    css_src = BASE_DIR / "static" / "style.css"
    js_src = BASE_DIR / "static" / "app.js"
    css_v = file_hash(css_src)
    js_v = file_hash(js_src)

    shutil.copyfile(css_src, DOCS_DIR / "style.css")
    shutil.copyfile(js_src, DOCS_DIR / "app.js")

    html = (BASE_DIR / "templates" / "index.html").read_text(encoding="utf-8")
    html = html.replace(
        "{{ url_for('static', filename='style.css') }}?v={{ asset_v | default('3') }}",
        f"./style.css?v={css_v}",
    )
    html = html.replace(
        "{{ url_for('static', filename='app.js') }}?v={{ asset_v | default('3') }}",
        f"./app.js?v={js_v}",
    )
    (DOCS_DIR / "index.html").write_text(html, encoding="utf-8")
    print(f"Статикалық нұсқа сәтті жиналды: {DOCS_DIR} ({len(questions)} сұрақ, css={css_v}, js={js_v})")


if __name__ == "__main__":
    main()
