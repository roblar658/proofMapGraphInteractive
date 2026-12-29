"""Expressive American English TTS Engine with persistent local disk caching.

Voices the friendly everyday Explanation Dialogue and interactive Q&A follow-ups.
(Proof steps are strictly text-only interactive guides — zero voice synthesis on proofs.)
"""

from __future__ import annotations

import asyncio
import base64
import hashlib
import io
import os
import re
import subprocess
import time
import wave
from pathlib import Path
from typing import Literal

import httpx

from data.graph_builder import DELIVERY_STYLES, VOICE_CAST, get_node_by_id

BASE_DIR = Path(__file__).resolve().parent
CACHE_DIR = BASE_DIR / "audio_cache"
ENV_FILE = BASE_DIR / ".env"

EngineChoice = Literal["auto", "studio_tts", "cloud_tts", "standard_tts"]


def _load_dotenv() -> dict[str, str]:
    vals: dict[str, str] = {}
    if ENV_FILE.exists():
        for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            vals[k.strip()] = v.strip().strip('"').strip("'")
    return vals


def save_api_key(api_key: str) -> None:
    """Persist API key strictly in local .env and current process."""
    api_key = api_key.strip()
    existing = _load_dotenv()
    if api_key:
        existing["GEMINI_API_KEY"] = api_key
        os.environ["GEMINI_API_KEY"] = api_key
    else:
        existing.pop("GEMINI_API_KEY", None)
        os.environ.pop("GEMINI_API_KEY", None)

    lines = [
        "# Local voice synthesis credentials (excluded from git)",
        *(f"{k}={v}" for k, v in existing.items()),
        "",
    ]
    ENV_FILE.write_text("\n".join(lines), encoding="utf-8")


def get_studio_api_key() -> str:
    for key in ("GEMINI_API_KEY", "GOOGLE_API_KEY"):
        val = os.environ.get(key, "").strip()
        if val:
            return val
    dotenv = _load_dotenv()
    for key in ("GEMINI_API_KEY", "GOOGLE_API_KEY"):
        val = dotenv.get(key, "").strip()
        if val:
            return val
    return ""


def _prepare_expressive_text(text: str, emotion: str) -> str:
    clean = text.strip()
    clean = re.sub(r"\s*—\s*", " <short pause> ", clean, count=1)
    if emotion == "amused" and "<chuckle>" not in clean:
        clean = f"<chuckle> {clean}"
    elif emotion in ("dramatic", "urgent") and clean.startswith(("Wait", "Hold", "Whoa", "Stop")):
        clean = f"<breath> {clean}"
    return clean


def _chunk_text_standard(text: str, max_len: int = 175) -> list[str]:
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= max_len:
        return [text]

    parts: list[str] = []
    sentences = re.split(r"(?<=[.!?—])\s+", text)
    buf = ""
    for s in sentences:
        if not s:
            continue
        if len(buf) + len(s) + (1 if buf else 0) <= max_len:
            buf = f"{buf} {s}".strip()
        else:
            if buf:
                parts.append(buf)
            if len(s) <= max_len:
                buf = s
            else:
                words = s.split(" ")
                cur = ""
                for w in words:
                    if len(cur) + len(w) + (1 if cur else 0) <= max_len:
                        cur = f"{cur} {w}".strip()
                    else:
                        if cur:
                            parts.append(cur)
                        cur = w
                buf = cur
    if buf:
        parts.append(buf)
    return parts or [text[:max_len]]


def _escape_ssml(text: str) -> str:
    clean = re.sub(r"<[^>]+>", "", text)
    return (
        clean.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&apos;")
    )


class VoiceEngine:
    """Async voice synthesis manager with persistent per-turn disk cache."""

    def __init__(self) -> None:
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        self._adc_token: str | None = None
        self._adc_project: str | None = None
        self._adc_ts: float = 0.0
        self._cloud_enabled: bool | None = None
        self._locks: dict[str, asyncio.Lock] = {}

    def _get_lock(self, key: str) -> asyncio.Lock:
        if key not in self._locks:
            self._locks[key] = asyncio.Lock()
        return self._locks[key]

    def _refresh_adc(self) -> tuple[str | None, str | None]:
        now = time.time()
        if self._adc_token and (now - self._adc_ts) < 2400:
            return self._adc_token, self._adc_project

        env = os.environ.copy()
        prev = env.get("CLOUDSDK_METRICS_ENVIRONMENT", "")
        env["CLOUDSDK_METRICS_ENVIRONMENT"] = (
            f"{prev} datacloud.antigravity".strip() if prev else "datacloud.antigravity"
        )
        try:
            proj = subprocess.run(
                ["gcloud.cmd", "config", "get-value", "project"],
                capture_output=True,
                text=True,
                timeout=8,
                env=env,
            ).stdout.strip()
            tok = subprocess.run(
                ["gcloud.cmd", "auth", "application-default", "print-access-token"],
                capture_output=True,
                text=True,
                timeout=8,
                env=env,
            ).stdout.strip()
            if tok:
                self._adc_token = tok
                self._adc_project = proj or None
                self._adc_ts = now
                return self._adc_token, self._adc_project
        except Exception:
            pass
        return None, None

    async def status(self) -> dict:
        has_studio = bool(get_studio_api_key())
        tok, proj = await asyncio.to_thread(self._refresh_adc)
        has_adc = bool(tok)

        if has_adc and self._cloud_enabled is None:
            try:
                hdrs = {"Authorization": f"Bearer {tok}"}
                if proj:
                    hdrs["x-goog-user-project"] = proj
                async with httpx.AsyncClient(timeout=6.0) as client:
                    r = await client.get(
                        "https://texttospeech.googleapis.com/v1/voices?languageCode=en-US",
                        headers=hdrs,
                    )
                self._cloud_enabled = r.status_code == 200
            except Exception:
                self._cloud_enabled = False

        active_auto = (
            "studio_tts"
            if has_studio
            else ("cloud_tts" if self._cloud_enabled else "standard_tts")
        )
        cached_files = list(CACHE_DIR.glob("*.*"))
        return {
            "active_auto_engine": active_auto,
            "engines": {
                "studio_tts": {
                    "name": "Studio Expressive Voices (24 kHz WAV)",
                    "configured": has_studio,
                    "multi_speaker": True,
                    "voices": {k: v["studio_voice"] for k, v in VOICE_CAST.items()},
                    "setup_hint": (
                        "Active! Synthesizing natural American voices (Sulafat, Puck, Zephyr, Charon) for friendly everyday chats."
                        if has_studio
                        else "Add a Studio Voice API key below to unlock full 24 kHz American voices (Sulafat, Puck, Zephyr, Charon) and cohesive multi-speaker WAV chats."
                    ),
                },
                "cloud_tts": {
                    "name": "Cloud Neural Voices (SSML & Chirp HD)",
                    "configured": bool(self._cloud_enabled),
                    "has_adc": has_adc,
                    "project": proj,
                    "setup_hint": (
                        f"Active via local cloud credentials ({proj})."
                        if self._cloud_enabled
                        else (
                            f"Local cloud credentials detected ({proj}), but the Text-to-Speech service is not enabled on that project."
                            if has_adc
                            else "No local cloud credentials detected."
                        )
                    ),
                },
                "standard_tts": {
                    "name": "Standard US Voices (No Key Required)",
                    "configured": True,
                    "setup_hint": "Ready immediately with zero setup! Streams crisp American English chats with automatic local caching.",
                },
            },
            "cached_clips": len(cached_files),
        }

    def _resolve_engine(self, requested: EngineChoice) -> str:
        if requested != "auto":
            return requested
        if get_studio_api_key():
            return "studio_tts"
        if self._cloud_enabled:
            return "cloud_tts"
        return "standard_tts"

    def _cache_path(self, engine: str, node_id: str, tag: str, digest: str, ext: str) -> Path:
        safe_node = re.sub(r"[^A-Za-z0-9_-]", "_", node_id)
        return CACHE_DIR / f"{engine}__{safe_node}__{tag}__{digest[:10]}.{ext}"

    async def synthesize_text_turn(
        self,
        node_id: str,
        tag: str,
        speaker: str,
        emotion: str,
        text: str,
        requested_engine: EngineChoice = "auto",
    ) -> tuple[Path, str, str]:
        """Synthesize any friendly conversation turn (main explanation or interactive Q&A)."""
        engine = self._resolve_engine(requested_engine)
        if engine == "studio_tts" and not get_studio_api_key():
            engine = "cloud_tts" if self._cloud_enabled else "standard_tts"
        if engine == "cloud_tts" and not self._cloud_enabled:
            engine = "studio_tts" if get_studio_api_key() else "standard_tts"

        cast = VOICE_CAST.get(speaker, VOICE_CAST["Claire Bennett"])
        ds = DELIVERY_STYLES.get(emotion, DELIVERY_STYLES["warm"])

        sig_src = f"{engine}|{tag}|{speaker}|{cast['studio_voice']}|{emotion}|{ds['style']}|{text}"
        digest = hashlib.sha256(sig_src.encode("utf-8")).hexdigest()
        ext = "wav" if engine == "studio_tts" else "mp3"
        media_type = "audio/wav" if ext == "wav" else "audio/mpeg"
        out_path = self._cache_path(engine, node_id, tag, digest, ext)

        if out_path.exists() and out_path.stat().st_size > 200:
            return out_path, media_type, engine

        lock = self._get_lock(str(out_path))
        async with lock:
            if out_path.exists() and out_path.stat().st_size > 200:
                return out_path, media_type, engine

            try:
                if engine == "studio_tts":
                    raw = await self._synth_studio_single(
                        text=text,
                        voice=cast["studio_voice"],
                        style=ds["style"],
                        emotion=emotion,
                    )
                    out_path.write_bytes(raw)
                    return out_path, "audio/wav", "studio_tts"

                if engine == "cloud_tts":
                    raw = await self._synth_cloud_tts(
                        text=text,
                        chirp_voice=cast["cloud_chirp_voice"],
                        neural_voice=cast["cloud_neural_voice"],
                        ssml_rate=ds["ssml_rate"],
                        ssml_pitch=ds["ssml_pitch"],
                    )
                    out_path.write_bytes(raw)
                    return out_path, "audio/mpeg", "cloud_tts"
            except Exception as exc:
                print(f"[VoiceEngine] {engine} failed ({exc}); falling back to standard_tts", flush=True)
                engine = "standard_tts"
                sig_fb = f"standard_tts|{tag}|{speaker}|{emotion}|{text}"
                digest_fb = hashlib.sha256(sig_fb.encode("utf-8")).hexdigest()
                out_path = self._cache_path(engine, node_id, tag, digest_fb, "mp3")
                if out_path.exists() and out_path.stat().st_size > 200:
                    return out_path, "audio/mpeg", "standard_tts"

            raw = await self._synth_standard_us(text=text)
            out_path.write_bytes(raw)
            return out_path, "audio/mpeg", "standard_tts"

    async def synthesize_turn(
        self,
        node_id: str,
        turn_index: int,
        requested_engine: EngineChoice = "auto",
    ) -> tuple[Path, str, str]:
        node = get_node_by_id(node_id)
        if not node:
            raise KeyError(f"Unknown node_id: {node_id}")
        dialogue = node.get("explanation_dialogue", [])
        if turn_index < 0 or turn_index >= len(dialogue):
            raise IndexError(f"Turn {turn_index} out of range for {node_id}")
        t = dialogue[turn_index]
        return await self.synthesize_text_turn(
            node_id=node_id,
            tag=f"exp_t{turn_index}",
            speaker=t["speaker"],
            emotion=t["emotion"],
            text=t["text"],
            requested_engine=requested_engine,
        )

    async def synthesize_full_dialogue_studio(self, node_id: str, turns: list[dict], tag: str = "exp_full") -> tuple[Path, str]:
        """Generate a cohesive full-dialogue WAV using studio multi-speaker mode."""
        api_key = get_studio_api_key()
        if not api_key:
            raise RuntimeError("Studio API key is not configured")
        if not turns:
            raise ValueError(f"No dialogue turns for {node_id}")

        sig = hashlib.sha256(
            (f"studio_multi|{tag}|" + "|".join(f"{t['speaker']}:{t['emotion']}:{t['text']}" for t in turns)).encode("utf-8")
        ).hexdigest()
        out_path = self._cache_path("studio_multi", node_id, tag, sig, "wav")
        if out_path.exists() and out_path.stat().st_size > 400:
            return out_path, "audio/wav"

        speakers_seen: list[str] = []
        for t in turns:
            if t["speaker"] not in speakers_seen:
                speakers_seen.append(t["speaker"])

        if len(speakers_seen) != 2:
            wav_paths = []
            for idx, t in enumerate(turns):
                p, _, _ = await self.synthesize_text_turn(
                    node_id, f"{tag}_t{idx}", t["speaker"], t["emotion"], t["text"], "studio_tts"
                )
                wav_paths.append(p)
            buf = io.BytesIO()
            with wave.open(buf, "wb") as wout:
                params_set = False
                for p in wav_paths:
                    with wave.open(str(p), "rb") as win:
                        if not params_set:
                            wout.setparams(win.getparams())
                            params_set = True
                        wout.writeframes(win.readframes(win.getnframes()))
                        pause_bytes = int(win.getframerate() * 0.22) * win.getsampwidth() * win.getnchannels()
                        wout.writeframes(b"\x00" * pause_bytes)
            out_path.write_bytes(buf.getvalue())
            return out_path, "audio/wav"

        alias_map = {speakers_seen[0]: "SpeakerA", speakers_seen[1]: "SpeakerB"}
        speaker_configs = []
        for spk in speakers_seen:
            cast = VOICE_CAST.get(spk, VOICE_CAST["Claire Bennett"])
            speaker_configs.append({"speaker": alias_map[spk], "voice": cast["studio_voice"]})

        content_items = []
        for t in turns:
            ds = DELIVERY_STYLES.get(t["emotion"], DELIVERY_STYLES["warm"])
            content_items.append({
                "type": "text",
                "text": _prepare_expressive_text(t["text"], t["emotion"]),
                "annotations": [{
                    "type": "speech_metadata",
                    "speaker": alias_map[t["speaker"]],
                    "style": ds["style"],
                }],
            })

        payload = {
            "model": "gemini-3.8-flash-tts",
            "store": False,
            "input": [{"type": "user_input", "content": content_items}],
            "response_format": {"type": "audio"},
            "generation_config": {
                "speech_config": {"speakers": speaker_configs},
            },
        }
        raw = await self._call_studio_interactions(api_key, payload)
        out_path.write_bytes(raw)
        return out_path, "audio/wav"

    async def _synth_studio_single(self, text: str, voice: str, style: str, emotion: str) -> bytes:
        api_key = get_studio_api_key()
        payload = {
            "model": "gemini-3.8-flash-tts",
            "store": False,
            "input": [{
                "type": "user_input",
                "content": [{
                    "type": "text",
                    "text": _prepare_expressive_text(text, emotion),
                    "annotations": [{
                        "type": "speech_metadata",
                        "style": style,
                    }],
                }],
            }],
            "response_format": {"type": "audio"},
            "generation_config": {
                "speech_config": [{"voice": voice}],
            },
        }
        return await self._call_studio_interactions(api_key, payload)

    async def _call_studio_interactions(self, api_key: str, payload: dict) -> bytes:
        async with httpx.AsyncClient(timeout=90.0) as client:
            resp = await client.post(
                "https://generativelanguage.googleapis.com/v1beta/interactions",
                headers={
                    "x-goog-api-key": api_key,
                    "Content-Type": "application/json",
                },
                json=payload,
            )
        if resp.status_code != 200:
            raise RuntimeError(f"Studio TTS HTTP {resp.status_code}: {resp.text[:300]}")
        data = resp.json()
        audio_b64 = None
        for step in data.get("steps", []):
            if step.get("type") == "model_output":
                for item in step.get("content", []):
                    if item.get("type") == "audio" and item.get("data"):
                        audio_b64 = item["data"]
        if not audio_b64:
            raise RuntimeError("Studio TTS returned no audio payload")
        return base64.b64decode(audio_b64)

    async def _synth_cloud_tts(
        self,
        text: str,
        chirp_voice: str,
        neural_voice: str,
        ssml_rate: str,
        ssml_pitch: str,
    ) -> bytes:
        tok, proj = await asyncio.to_thread(self._refresh_adc)
        if not tok:
            raise RuntimeError("No cloud ADC token available")
        hdrs = {"Authorization": f"Bearer {tok}", "Content-Type": "application/json"}
        if proj:
            hdrs["x-goog-user-project"] = proj

        ssml = (
            f'<speak><prosody rate="{ssml_rate}" pitch="{ssml_pitch}">'
            f"{_escape_ssml(text)}</prosody></speak>"
        )
        payload = {
            "input": {"ssml": ssml},
            "voice": {"languageCode": "en-US", "name": neural_voice},
            "audioConfig": {"audioEncoding": "MP3", "speakingRate": 1.0},
        }
        async with httpx.AsyncClient(timeout=25.0) as client:
            resp = await client.post(
                "https://texttospeech.googleapis.com/v1/text:synthesize",
                headers=hdrs,
                json=payload,
            )
            if resp.status_code != 200:
                payload2 = {
                    "input": {"text": re.sub(r"<[^>]+>", "", text)},
                    "voice": {"languageCode": "en-US", "name": chirp_voice},
                    "audioConfig": {"audioEncoding": "MP3"},
                }
                resp = await client.post(
                    "https://texttospeech.googleapis.com/v1/text:synthesize",
                    headers=hdrs,
                    json=payload2,
                )
        if resp.status_code != 200:
            raise RuntimeError(f"Cloud TTS HTTP {resp.status_code}: {resp.text[:300]}")
        b64 = resp.json().get("audioContent")
        if not b64:
            raise RuntimeError("Cloud TTS returned empty audioContent")
        return base64.b64decode(b64)

    async def _synth_standard_us(self, text: str) -> bytes:
        chunks = _chunk_text_standard(text, max_len=175)
        audio_parts: list[bytes] = []
        async with httpx.AsyncClient(timeout=15.0) as client:
            for chunk in chunks:
                resp = await client.get(
                    "https://translate.google.com/translate_tts",
                    params={
                        "ie": "UTF-8",
                        "q": chunk,
                        "tl": "en-US",
                        "client": "tw-ob",
                    },
                    headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"},
                )
                if resp.status_code != 200 or len(resp.content) < 100:
                    raise RuntimeError(f"Standard TTS HTTP {resp.status_code}")
                audio_parts.append(resp.content)
        return b"".join(audio_parts)


tts_engine = VoiceEngine()
