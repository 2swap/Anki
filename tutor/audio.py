"""Spoken audio for questions, generated with ElevenLabs (the voices in Vocab/tts.py).

The tutor puts "audio": {"lang": "Spanish", "text": "..."} on a question in
live/worksheet.json. A worker thread notices it, generates live/audio/<qid>.mp3 once,
and the page plays it with the prompt. The text is the transcript: the page shows it only
after the question is graded, or in place of the audio if generation fails, so the
question stays answerable.

Each clip costs ElevenLabs credits, so clips are capped in length and in number per
session. A rejected or failed clip goes to the tutor once as an "audio_error" message.

Clickable phrases: anywhere in the worksheet's text the tutor may write [[Spanish|¿Qué
hora es?]], and the page shows the phrase as a link that plays it. Those clips are made
only when first clicked (say()), only for phrases the worksheet actually marks, and are
kept in SAY_CACHE across sessions, so a phrase is paid for once.
"""
import hashlib
import json
import re
import sys
import threading
import time
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
TTS = REPO / "Vocab" / "tts.py"
QID = re.compile(r"^[A-Za-z0-9_-]+$")
SCAN_INTERVAL = 1.0
MAX_CHARS = 300          # per clip
MAX_CLIPS = 60           # per session
SAY_CACHE = Path(__file__).resolve().parent / "audio_cache"
MAX_SAY_CLIPS = 300      # newly generated clickable-phrase clips per session
# The page's marker syntax; keep in sync with SAY in worksheet.html.
SAY = re.compile(r"\[\[([A-Z][A-Za-z ]*)\|([^\[\]|]+?)\]\]")


def strings(value):
    """Every string in a JSON value."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for v in value.values():
            yield from strings(v)
    elif isinstance(value, list):
        for v in value:
            yield from strings(v)


def languages():
    """Languages Vocab/tts.py has a voice for."""
    return set(re.findall(r'language\s*==\s*"([^"]+)"', TTS.read_text()))


class Audio:
    def __init__(self, live_dir, worksheet, notify):
        self.dir = Path(live_dir) / "audio"
        self.worksheet = Path(worksheet)
        self.notify = notify
        self.lock = threading.Lock()
        self.state = {}      # qid -> "generating" | "ready" | "failed"
        self.made = 0
        self.tts = None      # Vocab/tts.py, imported on first use (it reads ~/elevenlabskey)
        self.said = 0        # clickable-phrase clips generated this session
        self.say_locks = {}  # cache key -> lock, so a double click generates once

    def start(self):
        self.dir.mkdir(parents=True, exist_ok=True)
        for old in self.dir.glob("*.mp3"):
            old.unlink()
        self.langs = languages()
        threading.Thread(target=self._run, daemon=True).start()
        return self

    def states(self):
        with self.lock:
            return dict(self.state)

    def path(self, qid):
        """The mp3 for a question, if it's ready."""
        if not QID.match(qid):
            return None
        with self.lock:
            ready = self.state.get(qid) == "ready"
        return self.dir / f"{qid}.mp3" if ready else None

    def _generate(self, text, lang, out):
        if self.tts is None:
            sys.path.insert(0, str(TTS.parent))
            import tts
            self.tts = tts
        self.tts.generate_tts(text, lang, str(out))

    def say(self, lang, text):
        """The mp3 for a clickable phrase, generating it on first request.
        Returns (path, None) or (None, error)."""
        lang, text = str(lang or ""), str(text or "")
        try:
            marked = {(m[1], m[2]) for s in strings(json.loads(self.worksheet.read_text()))
                      for m in SAY.finditer(s)}
        except (OSError, json.JSONDecodeError):
            return None, "worksheet not ready"
        if (lang, text) not in marked:
            return None, "not a phrase on the worksheet"
        if lang not in self.langs:
            return None, f"no voice for {lang}"
        if len(text.strip()) > MAX_CHARS:
            return None, "phrase too long"
        key = hashlib.sha256(f"{lang}\n{text.strip()}".encode()).hexdigest()[:32]
        out = SAY_CACHE / f"{key}.mp3"
        with self.lock:
            key_lock = self.say_locks.setdefault(key, threading.Lock())
        with key_lock:
            if out.exists():
                return out, None
            with self.lock:
                if self.said >= MAX_SAY_CLIPS:
                    return None, "this session's audio limit is used up"
                self.said += 1
            SAY_CACHE.mkdir(exist_ok=True)
            tmp = out.with_suffix(".tmp")
            try:
                self._generate(text.strip(), lang, tmp)
                tmp.replace(out)
            except Exception as e:   # network, credits, missing key
                tmp.unlink(missing_ok=True)
                print(f"say {lang} {text!r}: {e}", flush=True)
                return None, "generation failed"
            return out, None

    def _run(self):
        while True:
            try:
                questions = json.loads(self.worksheet.read_text()).get("questions", [])
            except (OSError, json.JSONDecodeError):
                questions = []
            for q in questions:
                qid, spec = q.get("id"), q.get("audio")
                if not spec or not isinstance(qid, str) or not QID.match(qid):
                    continue
                with self.lock:
                    if qid in self.state:
                        continue
                    self.state[qid] = "generating"
                self._make(qid, spec)
            time.sleep(SCAN_INTERVAL)

    def _fail(self, qid, error):
        with self.lock:
            self.state[qid] = "failed"
        print(f"audio {qid}: {error}", flush=True)
        self.notify(json.dumps({"audio_error": {"id": qid, "error": error}}, ensure_ascii=False))

    def _make(self, qid, spec):
        lang = spec.get("lang") if isinstance(spec, dict) else None
        text = str(spec.get("text", "")).strip() if isinstance(spec, dict) else ""
        if lang not in self.langs:
            return self._fail(qid, f"no voice for {lang!r}; use one of: {', '.join(sorted(self.langs))}")
        if not text or len(text) > MAX_CHARS:
            return self._fail(qid, f"text must be 1 to {MAX_CHARS} characters")
        with self.lock:
            if self.made >= MAX_CLIPS:
                over = True
            else:
                over = False
                self.made += 1
        if over:
            return self._fail(qid, f"the session's limit of {MAX_CLIPS} clips is used up; ask no more listening questions")
        out = self.dir / f"{qid}.mp3"
        try:
            self._generate(text, lang, out)
        except Exception as e:   # network, credits, missing key: the page falls back to the text
            out.unlink(missing_ok=True)
            return self._fail(qid, f"generation failed: {e}"[:300])
        with self.lock:
            self.state[qid] = "ready"
