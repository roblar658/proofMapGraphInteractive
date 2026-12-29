"""Native Python audio playback manager with real-time 30 FPS PCM waveform lip-sync.

Decodes MP3/WAV via pygame.mixer.Sound into a NumPy RMS amplitude envelope so the
Warcraft 3–style talking character portrait moves its mouth in exact sync with speech!
"""

from __future__ import annotations

import asyncio
import ctypes
import math
import os
import subprocess
import threading
import time
from pathlib import Path
from typing import Callable

os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")

import numpy as np

from tts_engine import EngineChoice, tts_engine

try:
    import pygame
except Exception:  # pragma: no cover
    pygame = None  # type: ignore[assignment]


ENGINE_DISPLAY_NAMES = {
    "studio_tts": "Studio Voices ✓",
    "cloud_tts": "Cloud Voices ✓",
    "standard_tts": "Standard US ✓",
    "offline_us": "Offline US Voice",
    "studio_multi": "Studio Multi-Speaker",
}


def _compute_rms_envelope(sound: "pygame.mixer.Sound", fps: int = 28) -> list[float]:
    """Compute normalized [0..1] amplitude envelope directly from decoded MP3/WAV PCM samples."""
    try:
        arr = pygame.sndarray.array(sound)
        if arr.ndim == 2:
            mono = arr.astype(np.float32).mean(axis=1)
        else:
            mono = arr.astype(np.float32)
        total_samples = len(mono)
        dur = max(0.05, float(sound.get_length()))
        n_frames = max(1, int(round(dur * fps)))
        hop = max(1, total_samples // n_frames)
        rms_vals = []
        for i in range(n_frames):
            seg = mono[i * hop : (i + 1) * hop]
            if len(seg) == 0:
                rms_vals.append(0.0)
            else:
                rms_vals.append(float(np.sqrt(np.mean(seg * seg))))
        peak = max(rms_vals) if rms_vals else 1.0
        if peak < 1e-4:
            return [0.0] * n_frames
        # Slight upward curve so conversational speech opens mouth clearly like Warcraft 3
        p92 = float(np.percentile(rms_vals, 92))
        norm = max(p92, peak * 0.45, 1e-4)
        return [min(1.0, (v / norm) ** 0.72) for v in rms_vals]
    except Exception:
        return []


def _text_fallback_envelope(text: str, elapsed: float) -> float:
    """Synthetic syllable envelope used only if offline SAPI fallback speaks."""
    if not text:
        return 0.0
    pos = int(elapsed * 14.0) % max(1, len(text))
    ch = text[pos].lower()
    if ch in ".,!?;:— ":
        return 0.03
    if ch in "aeiouy":
        return 0.78 + 0.18 * math.sin(elapsed * 18.0)
    return 0.34 + 0.15 * abs(math.sin(elapsed * 12.0))


class NativeAudioPlayer:
    """Thread-safe native audio player with lookahead prefetch and real-time lip-sync."""

    def __init__(self) -> None:
        self._loop = asyncio.new_event_loop()
        self._loop_thread = threading.Thread(target=self._run_loop, daemon=True)
        self._loop_thread.start()

        self._session_lock = threading.Lock()
        self._session_id = 0
        self._playing = False
        self._current_turn_idx = -1
        self._volume = 0.92
        self._turn_pause_sec = 0.28

        self._mixer_ok = False
        self._init_mixer()
        self._sapi_proc: subprocess.Popen | None = None

    def _run_loop(self) -> None:
        asyncio.set_event_loop(self._loop)
        self._loop.run_forever()

    def _init_mixer(self) -> None:
        if pygame is None:
            return
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(frequency=24000, size=-16, channels=2)
            pygame.mixer.music.set_volume(self._volume)
            self._mixer_ok = True
        except Exception:
            self._mixer_ok = False

    @property
    def is_playing(self) -> bool:
        return self._playing

    @property
    def current_turn_idx(self) -> int:
        return self._current_turn_idx

    def set_volume(self, vol: float) -> None:
        self._volume = max(0.0, min(1.0, float(vol)))
        if self._mixer_ok and pygame is not None:
            try:
                pygame.mixer.music.set_volume(self._volume)
                pygame.mixer.Channel(0).set_volume(self._volume)
            except Exception:
                pass

    def set_turn_pause(self, seconds: float) -> None:
        self._turn_pause_sec = max(0.05, min(1.5, float(seconds)))

    def get_status_async(self, callback: Callable[[dict], None]) -> None:
        def _worker() -> None:
            try:
                fut = asyncio.run_coroutine_threadsafe(tts_engine.status(), self._loop)
                res = fut.result(timeout=12)
                callback(res)
            except Exception:
                pass

        threading.Thread(target=_worker, daemon=True).start()

    def stop(self) -> None:
        with self._session_lock:
            self._session_id += 1
            self._playing = False
            self._current_turn_idx = -1

        if self._mixer_ok and pygame is not None:
            try:
                pygame.mixer.Channel(0).stop()
                pygame.mixer.music.stop()
                if hasattr(pygame.mixer.music, "unload"):
                    pygame.mixer.music.unload()
            except Exception:
                pass

        self._stop_mci()
        if self._sapi_proc is not None:
            try:
                self._sapi_proc.terminate()
            except Exception:
                pass
            self._sapi_proc = None

    def _stop_mci(self) -> None:
        if os.name != "nt":
            return
        try:
            ctypes.windll.winmm.mciSendStringW("stop sa_clip", None, 0, None)
            ctypes.windll.winmm.mciSendStringW("close sa_clip", None, 0, None)
        except Exception:
            pass

    def _play_file_blocking(
        self,
        path: Path,
        session: int,
        text_hint: str = "",
        on_lip_sync: Callable[[float, int], None] | None = None,
    ) -> None:
        fps = 28
        dt = 1.0 / fps

        # Preferred path: pygame.mixer.Sound + Channel(0) -> true PCM RMS lip-sync!
        if self._mixer_ok and pygame is not None:
            try:
                snd = pygame.mixer.Sound(str(path))
                env = _compute_rms_envelope(snd, fps=fps)
                ch = pygame.mixer.Channel(0)
                ch.set_volume(self._volume)
                t0 = time.perf_counter()
                ch.play(snd)
                frame = 0
                while ch.get_busy():
                    if self._session_id != session:
                        ch.stop()
                        return
                    elapsed = time.perf_counter() - t0
                    if on_lip_sync is not None:
                        if env:
                            fidx = min(len(env) - 1, int(elapsed * fps))
                            amp = env[fidx]
                        else:
                            amp = _text_fallback_envelope(text_hint, elapsed)
                        on_lip_sync(amp, frame)
                    frame += 1
                    time.sleep(dt)
                if on_lip_sync is not None:
                    on_lip_sync(0.0, 0)
                return
            except Exception:
                # Secondary path: pygame.mixer.music with synthetic syllable lip-sync
                try:
                    pygame.mixer.music.load(str(path))
                    pygame.mixer.music.set_volume(self._volume)
                    t0 = time.perf_counter()
                    pygame.mixer.music.play()
                    frame = 0
                    while pygame.mixer.music.get_busy():
                        if self._session_id != session:
                            pygame.mixer.music.stop()
                            return
                        if on_lip_sync is not None:
                            on_lip_sync(_text_fallback_envelope(text_hint, time.perf_counter() - t0), frame)
                        frame += 1
                        time.sleep(dt)
                    if hasattr(pygame.mixer.music, "unload"):
                        pygame.mixer.music.unload()
                    if on_lip_sync is not None:
                        on_lip_sync(0.0, 0)
                    return
                except Exception:
                    pass

        if os.name == "nt":
            self._stop_mci()
            winmm = ctypes.windll.winmm
            winmm.mciSendStringW(f'open "{path}" alias sa_clip', None, 0, None)
            t0 = time.perf_counter()
            winmm.mciSendStringW("play sa_clip", None, 0, None)
            buf = ctypes.create_unicode_buffer(64)
            frame = 0
            while True:
                if self._session_id != session:
                    self._stop_mci()
                    return
                winmm.mciSendStringW("status sa_clip mode", buf, 64, None)
                if buf.value.strip().lower() != "playing":
                    break
                if on_lip_sync is not None:
                    on_lip_sync(_text_fallback_envelope(text_hint, time.perf_counter() - t0), frame)
                frame += 1
                time.sleep(0.05)
            self._stop_mci()
            if on_lip_sync is not None:
                on_lip_sync(0.0, 0)

    def _speak_offline_us_blocking(
        self,
        text: str,
        speaker: str,
        session: int,
        on_lip_sync: Callable[[float, int], None] | None = None,
    ) -> None:
        if os.name != "nt":
            return
        safe_txt = text.replace("'", "''")
        prefer_female = "Claire" in speaker or "Hannah" in speaker
        gender = "Female" if prefer_female else "Male"
        ps_cmd = (
            "Add-Type -AssemblyName System.Speech; "
            "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
            f"$v = $s.GetInstalledVoices() | Where-Object {{ $_.VoiceInfo.Culture.Name -eq 'en-US' -and $_.VoiceInfo.Gender -eq '{gender}' }} | Select-Object -First 1; "
            "if (-not $v) { $v = $s.GetInstalledVoices() | Where-Object { $_.VoiceInfo.Culture.Name -like 'en-*' } | Select-Object -First 1 }; "
            "if ($v) { $s.SelectVoice($v.VoiceInfo.Name) }; "
            f"$s.Volume = {int(self._volume * 100)}; "
            f"$s.Speak('{safe_txt}')"
        )
        try:
            t0 = time.perf_counter()
            proc = subprocess.Popen(
                ["powershell", "-NoProfile", "-Command", ps_cmd],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
            )
            self._sapi_proc = proc
            frame = 0
            while proc.poll() is None:
                if self._session_id != session:
                    proc.terminate()
                    return
                if on_lip_sync is not None:
                    on_lip_sync(_text_fallback_envelope(text, time.perf_counter() - t0), frame)
                frame += 1
                time.sleep(0.05)
        except Exception:
            pass
        finally:
            self._sapi_proc = None
            if on_lip_sync is not None:
                on_lip_sync(0.0, 0)

    def play_turns(
        self,
        node_id: str,
        turns: list[dict],
        start_idx: int,
        engine_choice: str,
        on_turn_start: Callable[[int, dict, int], None],
        on_engine_badge: Callable[[str], None],
        on_status: Callable[[str], None],
        on_finished: Callable[[bool], None],
        on_lip_sync: Callable[[float, int], None] | None = None,
    ) -> None:
        """Play friendly everyday turns with real-time waveform lip-sync callbacks."""
        if not turns:
            on_finished(False)
            return

        self.stop()
        with self._session_lock:
            session = self._session_id
            self._playing = True

        def _worker() -> None:
            prefetched: dict[int, asyncio.Future] = {}

            def _submit(idx: int) -> asyncio.Future:
                if idx not in prefetched:
                    t = turns[idx]
                    req: EngineChoice = (
                        engine_choice  # type: ignore[assignment]
                        if engine_choice in ("auto", "studio_tts", "cloud_tts", "standard_tts")
                        else "auto"
                    )
                    tag = t.get("cache_tag", f"chat_t{idx}")
                    prefetched[idx] = asyncio.run_coroutine_threadsafe(
                        tts_engine.synthesize_text_turn(
                            node_id=node_id,
                            tag=tag,
                            speaker=t["speaker"],
                            emotion=t.get("emotion", "warm"),
                            text=t["text"],
                            requested_engine=req,
                        ),
                        self._loop,
                    )
                return prefetched[idx]

            try:
                for idx in range(max(0, start_idx), len(turns)):
                    if self._session_id != session:
                        return
                    turn = turns[idx]
                    self._current_turn_idx = idx
                    on_turn_start(idx, turn, len(turns))
                    on_status(f"Line {idx + 1}/{len(turns)} · {turn['speaker']}")

                    if engine_choice == "offline_us":
                        on_engine_badge(ENGINE_DISPLAY_NAMES["offline_us"])
                        self._speak_offline_us_blocking(turn["text"], turn["speaker"], session, on_lip_sync)
                        if self._session_id != session:
                            return
                        self._sleep_cancelable(self._turn_pause_sec, session)
                        continue

                    if idx + 1 < len(turns):
                        _submit(idx + 1)

                    try:
                        audio_path, _, engine_used = _submit(idx).result(timeout=60)
                        if self._session_id != session:
                            return
                        on_engine_badge(ENGINE_DISPLAY_NAMES.get(engine_used, engine_used))
                        self._play_file_blocking(audio_path, session, turn["text"], on_lip_sync)
                        if self._session_id != session:
                            return
                        self._sleep_cancelable(self._turn_pause_sec, session)
                    except Exception:
                        if self._session_id != session:
                            return
                        on_engine_badge("Offline US (Fallback)")
                        self._speak_offline_us_blocking(turn["text"], turn["speaker"], session, on_lip_sync)
                        if self._session_id != session:
                            return
                        self._sleep_cancelable(self._turn_pause_sec, session)

                if self._session_id == session:
                    with self._session_lock:
                        self._playing = False
                        self._current_turn_idx = -1
                    on_finished(True)
            except Exception as exc:
                if self._session_id == session:
                    with self._session_lock:
                        self._playing = False
                        self._current_turn_idx = -1
                    on_status(f"Playback error: {exc}")
                    on_finished(False)

        threading.Thread(target=_worker, daemon=True).start()

    def play_multi_speaker_studio(
        self,
        node_id: str,
        turns: list[dict],
        on_engine_badge: Callable[[str], None],
        on_status: Callable[[str], None],
        on_finished: Callable[[bool], None],
        on_lip_sync: Callable[[float, int], None] | None = None,
    ) -> None:
        self.stop()
        with self._session_lock:
            session = self._session_id
            self._playing = True

        def _worker() -> None:
            try:
                on_engine_badge(ENGINE_DISPLAY_NAMES["studio_multi"])
                on_status("Generating multi-speaker studio WAV…")
                fut = asyncio.run_coroutine_threadsafe(
                    tts_engine.synthesize_full_dialogue_studio(node_id, turns),
                    self._loop,
                )
                wav_path, _ = fut.result(timeout=95)
                if self._session_id != session:
                    return
                on_status("Playing full studio dialogue…")
                self._play_file_blocking(wav_path, session, "", on_lip_sync)
                if self._session_id == session:
                    with self._session_lock:
                        self._playing = False
                        self._current_turn_idx = -1
                    on_finished(True)
            except Exception as exc:
                if self._session_id == session:
                    with self._session_lock:
                        self._playing = False
                        self._current_turn_idx = -1
                    on_status(f"Studio error: {exc}")
                    on_finished(False)

        threading.Thread(target=_worker, daemon=True).start()

    def _sleep_cancelable(self, duration: float, session: int) -> None:
        end = time.time() + duration
        while time.time() < end:
            if self._session_id != session:
                return
            time.sleep(0.04)

    def shutdown(self) -> None:
        self.stop()
        try:
            self._loop.call_soon_threadsafe(self._loop.stop)
        except Exception:
            pass
        if self._mixer_ok and pygame is not None:
            try:
                pygame.mixer.quit()
            except Exception:
                pass
