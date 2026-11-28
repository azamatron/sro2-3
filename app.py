"""СӨЖ-2 және СӨЖ-3 емтиханына дайындық веб-қосымшасы (Java + Docker)."""

from __future__ import annotations

import json
import os
import random
import threading
import webbrowser
from pathlib import Path

from flask import Flask, jsonify, render_template, request
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name, TextLexer

from data import get_all_questions, get_cheatsheet

BASE_DIR = Path(__file__).resolve().parent
PROGRESS_FILE = BASE_DIR / "progress.json"

app = Flask(__name__)
app.config["JSON_AS_ASCII"] = False

FORMATTER = HtmlFormatter(nowrap=True, cssclass="highlight")


def highlight_code(code: str, lang: str = "text") -> str:
    """Pygments арқылы кодты HTML-ге бояу."""
    lang_map = {
        "java": "java",
        "python": "python",
        "dockerfile": "docker",
        "docker": "docker",
        "yaml": "yaml",
        "yml": "yaml",
        "bash": "bash",
        "sh": "bash",
        "json": "json",
        "ini": "ini",
        "text": "text",
    }
    lexer_name = lang_map.get((lang or "text").lower(), "text")
    try:
        lexer = get_lexer_by_name(lexer_name, stripall=False)
    except Exception:
        lexer = TextLexer()
    return highlight(code, lexer, FORMATTER)


def load_progress() -> dict:
    """Пайдаланушы прогресін progress.json файлынан оқу."""
    if not PROGRESS_FILE.exists():
        return {"statuses": {}, "favorites": [], "notes": {}, "quiz_scores": {}}
    try:
        with open(PROGRESS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            data.setdefault("statuses", {})
            data.setdefault("favorites", [])
            data.setdefault("notes", {})
            data.setdefault("quiz_scores", {})
            return data
    except Exception:
        return {"statuses": {}, "favorites": [], "notes": {}, "quiz_scores": {}}


def save_progress(data: dict) -> None:
    """Пайдаланушы прогресін progress.json файлына сақтау."""
    with open(PROGRESS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def prepare_question_for_client(q: dict) -> dict:
    """Сұрақ блоктарына синтаксистік бояу қосу."""
    item = dict(q)
    rendered_blocks = []
    for block in q.get("blocks", []):
        b = dict(block)
        if b.get("type") == "code":
            b["highlighted"] = highlight_code(b.get("content", ""), b.get("lang", "text"))
        rendered_blocks.append(b)
    item["blocks"] = rendered_blocks
    return item


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/questions")
def api_questions():
    questions = get_all_questions()
    prepared = [prepare_question_for_client(q) for q in questions]
    return jsonify({
        "total": len(prepared),
        "questions": prepared,
    })


@app.route("/api/cheatsheet")
def api_cheatsheet():
    return jsonify(get_cheatsheet())


@app.route("/api/progress", methods=["GET", "POST"])
def api_progress():
    if request.method == "GET":
        return jsonify(load_progress())

    payload = request.get_json(silent=True) or {}
    progress = load_progress()

    qid = payload.get("qid")
    action = payload.get("action")

    if action == "set_status" and qid:
        status = payload.get("status", "none")
        if status == "none":
            progress["statuses"].pop(qid, None)
        else:
            progress["statuses"][qid] = status
    elif action == "toggle_fav" and qid:
        favs = set(progress.get("favorites", []))
        if qid in favs:
            favs.remove(qid)
        else:
            favs.add(qid)
        progress["favorites"] = sorted(favs)
    elif action == "save_note" and qid:
        note = payload.get("note", "").strip()
        if note:
            progress["notes"][qid] = note
        else:
            progress["notes"].pop(qid, None)
    elif action == "save_score" and qid:
        progress["quiz_scores"][qid] = {
            "score": payload.get("score", 0),
            "max": payload.get("max", 0),
        }
    elif action == "reset_all":
        progress = {"statuses": {}, "favorites": [], "notes": {}, "quiz_scores": {}}

    save_progress(progress)
    return jsonify(progress)


@app.route("/api/exam")
def api_exam():
    """100 ұпайлық кездейсоқ емтихан билетін (К + Ф + С) құрастыру."""
    sozh = request.args.get("sozh", "all")
    subject = request.args.get("subject", "all")

    questions = get_all_questions()
    filtered = [
        q for q in questions
        if (sozh == "all" or q["sozh"] == sozh)
        and (subject == "all" or q["subject"] == subject)
    ]

    by_level = {"К": [], "Ф": [], "С": []}
    for q in filtered:
        if q["level"] in by_level:
            by_level[q["level"]].append(q)

    ticket = []
    for lvl in ("К", "Ф", "С"):
        pool = by_level[lvl]
        if pool:
            ticket.append(prepare_question_for_client(random.choice(pool)))

    return jsonify({"ticket": ticket})


def open_browser(port: int) -> None:
    webbrowser.open(f"http://127.0.0.1:{port}")


if __name__ == "__main__":
    env_port = os.environ.get("PORT")
    port = int(env_port or "5050")
    host = os.environ.get("HOST", "0.0.0.0" if env_port else "127.0.0.1")
    if not env_port and os.environ.get("NO_BROWSER") != "1":
        threading.Timer(1.0, open_browser, args=(port,)).start()
    print(f"СӨЖ-2 & СӨЖ-3 дайындық қосымшасы іске қосылды: http://{host}:{port}")
    app.run(host=host, port=port, debug=False)

