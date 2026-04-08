"""
Tripathi's Notes - Backend Server
Run: python server.py
Then open: http://localhost:5000
"""

from flask import Flask, jsonify, request, send_from_directory
import os, json

app = Flask(__name__, static_folder=".")

TOPICS = {
    "python":    "content/python",
    "sql":       "content/sql",
    "snowflake": "content/snowflake",
    "aiml":      "content/aiml",
}
NOTES_FILE = "notes.json"

# ── helpers ───────────────────────────────────────────────────────────────────

def find_content_file(base_path):
    for ext in [".md", ".docx"]:
        p = base_path + ext
        if os.path.exists(p):
            return p, ext
    if os.path.isdir(base_path):
        for fname in sorted(os.listdir(base_path)):
            low = fname.lower()
            if low.endswith(".md") or low.endswith(".docx"):
                ext = os.path.splitext(fname)[1].lower()
                return os.path.join(base_path, fname), ext
    return None, None

def read_docx(path):
    try:
        import mammoth
        with open(path, "rb") as f:
            return mammoth.convert_to_markdown(f).value
    except Exception:
        pass
    try:
        from docx import Document
        doc = Document(path)
        lines = []
        for para in doc.paragraphs:
            text = para.text.strip()
            if not text:
                lines.append(""); continue
            style = para.style.name if para.style else ""
            if "Heading 1" in style:   lines.append(f"# {text}")
            elif "Heading 2" in style: lines.append(f"## {text}")
            elif "Heading 3" in style: lines.append(f"### {text}")
            elif "List"      in style: lines.append(f"- {text}")
            else:                      lines.append(text)
        return "\n".join(lines)
    except Exception as e:
        return f"Error reading docx: {e}"

def load_notes():
    if os.path.exists(NOTES_FILE):
        try:
            raw = open(NOTES_FILE).read().strip()
            return json.loads(raw) if raw else {}
        except Exception:
            return {}
    return {}

def save_notes(notes):
    with open(NOTES_FILE, "w") as f:
        json.dump(notes, f, indent=2)

# ── routes ────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return send_from_directory(".", "index.html")

@app.route("/api/topic/<key>")
def get_topic(key):
    base = TOPICS.get(key)
    if not base:
        return jsonify({"error": "unknown topic"}), 404
    filepath, ext = find_content_file(base)
    if filepath is None:
        return jsonify({"content": None, "filepath": base, "ext": None})
    if ext == ".docx":
        content = read_docx(filepath)
    else:
        with open(filepath, encoding="utf-8") as f:
            content = f.read()
    return jsonify({"content": content, "filepath": filepath, "ext": ext})

@app.route("/api/notes")
def get_notes():
    return jsonify(load_notes())

@app.route("/api/notes", methods=["POST"])
def post_notes():
    data = request.json  # {filepath, lineKey, note}
    notes = load_notes()
    fp  = data["filepath"]
    key = data["lineKey"]
    txt = data.get("note", "").strip()
    if fp not in notes:
        notes[fp] = {}
    if txt:
        notes[fp][key] = txt
    elif key in notes.get(fp, {}):
        del notes[fp][key]
    save_notes(notes)
    return jsonify({"ok": True})

@app.route("/api/search")
def search():
    q = request.args.get("q", "").strip().lower()
    if not q:
        return jsonify([])
    notes = load_notes()
    results = []
    for key, base in TOPICS.items():
        filepath, ext = find_content_file(base)
        if filepath is None:
            continue
        if ext == ".docx":
            content = read_docx(filepath)
        else:
            with open(filepath, encoding="utf-8") as f:
                content = f.read()
        hits = []
        for line in content.split("\n"):
            if q in line.lower() and line.strip():
                hits.append(line.strip())
            if len(hits) >= 5:
                break
        note_hits = [v for v in notes.get(filepath, {}).values() if q in v.lower()]
        if hits or note_hits:
            results.append({"topic": key, "hits": hits, "noteHits": note_hits})
    return jsonify(results)

if __name__ == "__main__":
    app.run(debug=True, port=5000)