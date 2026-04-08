import streamlit as st
import os, json

st.set_page_config(page_title="Tripathi's Notes", layout="wide", page_icon="📓")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&family=Sora:wght@300;400;500;600&display=swap');
html, body, [class*="css"] { font-family: 'Sora', sans-serif; }
[data-testid="stSidebar"] { background: #0f0f0f; border-right: 1px solid #1e1e1e; }
[data-testid="stSidebar"] * { color: #aaa !important; }
[data-testid="stSidebar"] .stRadio label { font-family: 'JetBrains Mono', monospace !important; font-size: 13px !important; padding: 6px 0 !important; cursor: pointer !important; }
[data-testid="stSidebar"] .stRadio label:hover { color: #fff !important; }
.main .block-container { padding-top: 2rem; max-width: 860px; }
.stTextInput input { background: #111 !important; border: 1px solid #2a2a2a !important; border-radius: 6px !important; color: #eee !important; font-family: 'JetBrains Mono', monospace !important; font-size: 13px !important; }
.inline-note { background: #1a1a0e; border-left: 3px solid #d4a017; padding: 8px 14px; margin: 4px 0 12px; border-radius: 0 6px 6px 0; font-size: 13px; color: #c9a84c; font-family: 'JetBrains Mono', monospace; }
.stTextArea textarea { background: #111 !important; border: 1px solid #2a2a2a !important; color: #eee !important; font-family: 'JetBrains Mono', monospace !important; font-size: 13px !important; border-radius: 6px !important; }
.stButton button { background: #1a1a1a !important; color: #aaa !important; border: 1px solid #2a2a2a !important; border-radius: 6px !important; font-family: 'JetBrains Mono', monospace !important; font-size: 12px !important; }
.stButton button:hover { border-color: #d4a017 !important; color: #d4a017 !important; }
.search-hit { background: #111; border: 1px solid #2a2a2a; border-radius: 8px; padding: 14px 18px; margin-bottom: 10px; }
.search-hit h4 { color: #d4a017; font-size: 13px; margin: 0 0 6px; font-family: 'JetBrains Mono', monospace; }
.search-hit p { color: #888; font-size: 13px; margin: 0; line-height: 1.6; }
.hit-kw { color: #d4a017; font-weight: 600; }
.file-badge { display: inline-block; font-size: 11px; font-family: 'JetBrains Mono', monospace; padding: 2px 8px; border-radius: 4px; margin-bottom: 12px; }
.badge-md { background: #1a2a1a; color: #5a9e5a; border: 1px solid #2a4a2a; }
.badge-docx { background: #1a1a2e; color: #5a7ae0; border: 1px solid #2a2a5a; }
.coming-soon-box { background: #111; border: 1px solid #2a2a2a; border-left: 4px solid #d4a017; border-radius: 0 10px 10px 0; padding: 32px 36px; margin-top: 24px; text-align: center; }
.coming-soon-box h2 { color: #d4a017; font-family: 'JetBrains Mono', monospace; font-size: 22px; margin-bottom: 10px; }
.coming-soon-box p { color: #666; font-size: 14px; font-family: 'Sora', sans-serif; margin: 0; }
</style>
""", unsafe_allow_html=True)

TOPICS = {
    "🐍  Python":   "content/python",
    "🗄️  SQL":       "content/sql",
    "❄️  Snowflake": "content/snowflake",
    "🤖  AI / ML":  "content/aiml",
}
NOTES_FILE = "notes.json"

def find_content_file(base_path):
    for ext in [".md", ".docx"]:
        if os.path.exists(base_path + ext):
            return base_path + ext, ext
    if os.path.isdir(base_path):
        for fname in sorted(os.listdir(base_path)):
            low = fname.lower()
            if low.endswith(".md") or low.endswith(".docx"):
                ext = os.path.splitext(fname)[1].lower()
                return os.path.join(base_path, fname), ext
    return None, None

def read_docx_as_markdown(path):
    try:
        import mammoth
        with open(path, "rb") as f:
            result = mammoth.convert_to_markdown(f)
        md = result.value
        if md.strip():
            return md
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
            elif "List" in style:      lines.append(f"- {text}")
            else:                      lines.append(text)
        return "\n".join(lines)
    except Exception as e:
        return f"Could not read .docx: {e}"

def load_content(base_path):
    filepath, ext = find_content_file(base_path)
    if filepath is None:
        coming_soon = (
            "__COMING_SOON__"
        )
        return coming_soon, base_path + ".md", ".md"
    if ext == ".docx":
        return read_docx_as_markdown(filepath), filepath, ext
    with open(filepath, encoding="utf-8") as f:
        return f.read(), filepath, ext

def load_notes():
    if os.path.exists(NOTES_FILE):
        with open(NOTES_FILE) as f:
            raw = f.read().strip()
            if not raw:
                return {}
            try:
                return json.loads(raw)
            except json.JSONDecodeError:
                return {}
    return {}

def save_notes(notes):
    with open(NOTES_FILE, "w") as f:
        json.dump(notes, f, indent=2)

with st.sidebar:
    st.markdown("### 📓 Tripathi's Notes")
    st.markdown("---")
    mode = st.radio("", ["🔍  Search", *TOPICS.keys()], label_visibility="collapsed")
    st.markdown("---")
    for label, base in TOPICS.items():
        _, ext = find_content_file(base)
        color = "#5a9e5a" if ext == ".md" else ("#5a7ae0" if ext == ".docx" else "#555")
        tag   = ext if ext else "missing"
        name  = label.strip().split()[-1]
        st.markdown(f"<small style='color:{color}; font-family:monospace'>{name}  {tag}</small>", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("<small style='color:#444'>click ＋ on any line to add a note</small>", unsafe_allow_html=True)

all_notes = load_notes()

if mode == "🔍  Search":
    st.markdown("## 🔍 Search Notes")
    query = st.text_input("", placeholder="search across all topics and your notes...", label_visibility="collapsed")
    if query.strip():
        q = query.strip().lower()
        found = False
        for topic, base in TOPICS.items():
            content, filepath, _ = load_content(base)
            if content == "__COMING_SOON__":
                continue
            topic_notes = all_notes.get(filepath, {})
            hits      = [(i, ln) for i, ln in enumerate(content.split("\n")) if q in ln.lower() and ln.strip()]
            note_hits = [(k, v) for k, v in topic_notes.items() if q in v.lower()]
            if hits or note_hits:
                found = True
                st.markdown(f"**{topic}**")
                for _, line in hits[:5]:
                    hi = line.strip().replace(query, f'<span class="hit-kw">{query}</span>')
                    st.markdown(f'<div class="search-hit"><p>{hi}</p></div>', unsafe_allow_html=True)
                for _, note in note_hits:
                    hi = note.replace(query, f'<span class="hit-kw">{query}</span>')
                    st.markdown(f'<div class="search-hit"><h4>📌 your note</h4><p>{hi}</p></div>', unsafe_allow_html=True)
        if not found:
            st.info("No matches found.")
    else:
        st.markdown("<span style='color:#444'>Start typing to search all topics and notes.</span>", unsafe_allow_html=True)

else:
    base_path = TOPICS[mode]
    content, filepath, ext = load_content(base_path)

    # ── Coming Soon ──────────────────────────────────────────────────────────
    if content == "__COMING_SOON__":
        topic_icon = mode.split()[0]
        topic_name = " ".join(mode.strip().split()[1:])
        st.markdown(f"""
        <div class="coming-soon-box">
            <h2>{topic_icon} {topic_name} — Theory Coming Soon</h2>
            <p>This section is under construction. Notes will appear here once the content file is added.</p>
            <br>
            <p style="color:#444; font-size:12px; font-family:monospace">
                expected → <code style="color:#666">{base_path}.md</code> or <code style="color:#666">{base_path}.docx</code>
            </p>
        </div>
        """, unsafe_allow_html=True)
        st.stop()

    # ── Normal content ────────────────────────────────────────────────────────
    lines = content.split("\n")
    topic_notes = all_notes.get(filepath, {})

    badge_cls  = "badge-md" if ext == ".md" else "badge-docx"
    badge_text = "markdown  .md" if ext == ".md" else "word  .docx"
    st.markdown(f'<span class="file-badge {badge_cls}">{badge_text}</span>', unsafe_allow_html=True)

    if "note_open_line" not in st.session_state:
        st.session_state.note_open_line = None

    for i, line in enumerate(lines):
        line_key = str(i)
        has_note = line_key in topic_notes

        if line.strip():
            col1, col2 = st.columns([20, 1])
            with col1:
                st.markdown(line)
            with col2:
                btn_label = "📌" if has_note else "＋"
                if st.button(btn_label, key=f"btn_{i}", help="add / view note"):
                    st.session_state.note_open_line = (None if st.session_state.note_open_line == i else i)
        else:
            st.markdown(line)

        if has_note:
            st.markdown(f'<div class="inline-note">📌 {topic_notes[line_key]}</div>', unsafe_allow_html=True)

        if st.session_state.note_open_line == i:
            existing = topic_notes.get(line_key, "")
            new_note = st.text_area("your note", value=existing, key=f"ta_{i}",
                                    placeholder="type your note here...", label_visibility="collapsed", height=80)
            c1, c2, _ = st.columns([1, 1, 8])
            with c1:
                if st.button("save", key=f"save_{i}"):
                    if new_note.strip():
                        topic_notes[line_key] = new_note.strip()
                    elif line_key in topic_notes:
                        del topic_notes[line_key]
                    all_notes[filepath] = topic_notes
                    save_notes(all_notes)
                    st.session_state.note_open_line = None
                    st.rerun()
            with c2:
                if st.button("cancel", key=f"cancel_{i}"):
                    st.session_state.note_open_line = None
                    st.rerun()