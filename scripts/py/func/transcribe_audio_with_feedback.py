# scripts/py/func/transcribe_audio_with_feedback.py

import json
import os
import platform
import queue
import runpy
import time
from pathlib import Path

import numpy as np
import sounddevice as sd
import webrtcvad  # NEU: Import für Voice Activity Detection

from scripts.py.func import global_state

from .audio_manager import mute_microphone, unmute_microphone
from .log_memory_details import log4DEV
from .manage_audio_routing import manage_audio_routing
from .notify import notify

# from .config.dynamic_settings import settings
from scripts.py.func.config.dynamic_settings import DynamicSettings
settings = DynamicSettings()


SAMPLE_RATE = settings.SAMPLE_RATE

# WAKE_PHANTOM

# Aktuell in Tübingen sind es 12 Grad, gefühlt wie 12 Grad. Die Vorhersage meldet: Leicht Bewölkt.
# sys.path.insert(0, str(SL5NET_AURA_PROJECT_ROOT / "config" / "maps" / "plugins" / "internals" / "de-DE"))

# from Path(SL5NET_AURA_PROJECT_ROOT / "config" / "maps" / "plugins" / "internals" / "de-DE" / "aura_constants") import WAKE_PHANTOM

# import importlib
# TMP_DIR = Path("C:/tmp") if platform.system() == "Windows" else Path("/tmp")
# PROJECT_ROOT_FILE = TMP_DIR / "sl5_aura" / "sl5net_aura_project_root"
# SL5NET_AURA_PROJECT_ROOT = Path(PROJECT_ROOT_FILE.read_text(encoding="utf-8"))
# aura_constants_path = Path(SL5NET_AURA_PROJECT_ROOT) / "config" / "maps" / "plugins" / "internals" / "de-DE" / "aura_constants.py"
# aura_constants_spec = importlib.util.spec_from_file_location("aura_constants_dyn", aura_constants_path)
# aura_constants_module = importlib.util.module_from_spec(aura_constants_spec)
# aura_constants_spec.loader.exec_module(aura_constants_module)
# WAKE_PHANTOM = getattr(aura_constants_module, "WAKE_PHANTOM")


# import importlib.util
# TMP_DIR = Path("C:/tmp") if platform.system() == "Windows" else Path("/tmp")
# PROJECT_ROOT_FILE = TMP_DIR / "sl5_aura" / "sl5net_aura_project_root"
# SL5NET_AURA_PROJECT_ROOT = Path(PROJECT_ROOT_FILE.read_text(encoding="utf-8"))
# aura_constants_path = Path(SL5NET_AURA_PROJECT_ROOT) / "config" / "maps" / "plugins" / "internals" / "de-DE" / "aura_constants.py"
# aura_constants_spec = importlib.util.spec_from_file_location(aura_constants_path, aura_constants_path)
# aura_constants_module = importlib.util.module_from_spec(aura_constants_spec)
# WAKE_PHANTOM = getattr(aura_constants_module, "WAKE_PHANTOM")

#
# import runpy
# TMP_DIR = Path("C:/tmp") if platform.system() == "Windows" else Path("/tmp")
# prf = TMP_DIR / "sl5_aura" / "sl5net_aura_project_root"
# SL5NET_AURA_PROJECT_ROOT = Path(prf.read_text(encoding="utf-8"))
# acp = Path(SL5NET_AURA_PROJECT_ROOT) / "config" / "maps" / "plugins" / "internals" / "de-DE" / "aura_constants.py"
# WAKE_PHANTOM = runpy.run_path(acp)["WAKE_PHANTOM"]
#
# TMP_DIR = Path("C:/tmp") if platform.system() == "Windows" else Path("/tmp")
# PROJECT_ROOT_FILE = TMP_DIR / "sl5_aura" / "sl5net_aura_project_root"
# SL5NET_AURA_PROJECT_ROOT = Path(PROJECT_ROOT_FILE.read_text(encoding="utf-8"))
# aura_constants_path = Path(SL5NET_AURA_PROJECT_ROOT) / "config" / "maps" / "plugins" / "internals" / "de-DE" / "aura_constants.py"
# WAKE_PHANTOM = (lambda p, n: (lambda m: getattr(m, n))(
#     (lambda s: (lambda mod: (s.loader.exec_module(mod), mod)[1])(importlib.util.module_from_spec(s)))(
#         importlib.util.spec_from_file_location(p.stem, p)
#     )
# ))(aura_constants_path, "WAKE_PHANTOM")


from scripts.py.func.get_project_root import get_aura_project_root

SL5NET_AURA_PROJECT_ROOT = get_aura_project_root()

acp = SL5NET_AURA_PROJECT_ROOT / "config" / "maps" / "plugins" / "internals" / "de-DE" / "aura_constants.py"

WAKE_PHANTOM = runpy.run_path(acp)["WAKE_PHANTOM"]



global AUTO_ENTER_AFTER_DICTATION_global  # noqa: F824
# Is there a better way to write that? Always awake now. Okay, good. It's currently 12 degrees in Tübingen, it feels like 12 degrees. The forecast says: Partly cloudy.
#

# 2. Logic for 48kHz to 16kHz
NATIVE_RATE = 48000
VOSK_RATE = 16000


# def manage_audio_routing(mode):
#     """
#     Automates the pactl commands based on the selected mode.
#     """
#     # Always attempt to clean up existing virtual modules first to avoid duplicates
#     subprocess.run(["pactl", "unload-module", "module-loopback"], capture_output=True)
#     subprocess.run(["pactl", "unload-module", "module-null-sink"], capture_output=True)
#
#     if mode == 'MIC_AND_DESKTOP':
#         # 1. Create the virtual sink
#         subprocess.run(["pactl", "load-module", "module-null-sink", "sink_name=mic_and_desktop_Sink"], check=True)
#         # 2. Route Microphone to the virtual sink
#         subprocess.run(["pactl", "load-module", "module-loopback", "source=@DEFAULT_SOURCE@", "sink=mic_and_desktop_Sink"], check=True)
#         # 3. Route Desktop Audio (Monitor) to the virtual sink
#         # Note: Replace '60' with the dynamic detection or the confirmed ID for your desktop monitor
#         subprocess.run(["pactl", "load-module", "module-loopback", "source=60", "sink=mic_and_desktop_Sink"], check=True)



# scripts/py/func/transcribe_audio_with_feedback.py:113


def _is_silence_phantom(
    text: str, seconds_since_voice: float, wake_phantoms: set[str]
) -> bool:
    """Return True when text is likely a Vosk silence hallucination."""
    cleaned = text.strip().lower()
    if not cleaned:
        return False
    # if cleaned in wake_phantoms and seconds_since_voice > 1.5:
    if cleaned in wake_phantoms:
        return True
    return len(cleaned.split()) == 1 and seconds_since_voice > 3.0


def _handle_final_result(
    recognizer, logger, use_final: bool = False, is_phantom=None
):
    raw = recognizer.FinalResult() if use_final else recognizer.Result()
    result = json.loads(raw)
    text = result.get('text')
    if text and is_phantom is not None and is_phantom(text):
        logger.debug(f"Filtered silence phantom chunk: '{text}'")
        recognizer.Reset()
        return None    
    if text:
        logger.info(f"________________________________ {text} __________________________________________")
        logger.info(f"📢📢📢 ######################### {text} ##########################################")
        logger.info("📢📢📢             🎙️ 🎤 ")
        logger.info(f"📢📢📢-----> Yielding chunk: 📢 {text}")

        try:
            global_state.add_recognition(text)
        except Exception as e:
            logger.error(f"Could not save latest_recognition: {e}")
        return text
    return None




def _get_downsampled_data2(raw_data, input_rate):
    """Converts raw queue data to 16kHz PCM if needed.
    Sie erscheinen namentlich nur in PulseAudio/PipeWire-Tools (pavucontrol, pactl, pw-top).

    In sounddevice (ALSA) erscheinen sie fast nie als eigene Einträge, sondern sind „versteckt“ hinter den generischen Brücken-Geräten:
    Device 8 (pipewire)
    Device 9 (pulse)
    Device 10 (default)

    """
    if input_rate == 48000:
        audio_np = np.frombuffer(raw_data, dtype=np.int16)
        # return audio_np[::3].tobytes() ; alt. 2026-0101-1137
        data = audio_np[::3, 0].tobytes()  # Nur linker Kanal, jedes 3. Sample
        return data
    return raw_data

# py/func/transcribe_audio_with_feedback.py:47
def _get_downsampled_data(raw_data, input_rate, logger):
    if input_rate == 48000:

        # Im Test (1.1.'26 13:04 Thu) war die Lösung B mit dem Headset deutlich besser.

        # Lösung B:
        # version before: 1.1.'26 12:19 Thu
        # works but it's not a real mono:
        logger.debug("Downsampling 48kHz Stereo to 16kHz Mono")
        audio_np = np.frombuffer(raw_data, dtype=np.int16)
        return audio_np[::3].tobytes()

        # Lösung A:
        # 1. Von Bytes zu Stereo-Array (2 Kanäle) …. neer versuch mit mono 1.1.'26 12:45 Thu
        audio_np = np.frombuffer(raw_data, dtype=np.int16).reshape(-1, 2)
        return audio_np[::3, 0].tobytes()

        # return data

        """
Lösung A (reshape) vermutlich technisch besser?
Warum?
Bei Lösung B springst du im Zeitverlauf zwischen linkem und rechtem Kanal hin und her (L0, R1, L3, R4…).
Das erzeugt Phasenfehler und Verzerrungen.
Die Fehlerquote steigt, wenn links und rechts unterschiedliche Signale liegen (z. B. Stimme links, Musik rechts).
Lösung A ist nimmst nur einen Kanal (Links).
Wichtig: Bleib bei channels=2 im RawInputStream, sonst stürzt Lösung A mit einem Fehler ab!
        """

        # 1. Von Bytes zu Stereo-Array (2 Kanäle)
        audio_np = np.frombuffer(raw_data, dtype=np.int16).reshape(-1, 2)
        # 2. Nur linken Kanal [:, 0] nehmen & jedes 3. Sample [::3]
        return audio_np[::3, 0].tobytes()

    else:
        # happen when now input some times 3.1.'26 05:57 Sat.

        log4DEV(f'transcribe_audio_with_feedback.py:86 input_rate: {input_rate}',logger)
        return raw_data
        # data = raw_data
def _get_audio_data(q, input_rate):
    """Fetches and downsamples audio if necessary."""
    try:
        raw_data = q.get(timeout=0.1)
        if input_rate == 48000:
            return np.frombuffer(raw_data, dtype=np.int16)[::3].tobytes()
        return raw_data
    except queue.Empty:
        return None


def _is_voice_active2(data, vad, frame_bytes):
    """Checks a 16kHz chunk for voice activity."""
    for i in range(0, len(data), frame_bytes):
        frame = data[i:i + frame_bytes]
        if len(frame) == frame_bytes and vad.is_speech(frame, 16000):
            return True
    return False



def _is_voice_active(
    data, vad, frame_bytes, SAMPLE_RATE, min_frames: int = 1
):
    voice_frames = 0
    for i in range(0, len(data), frame_bytes):
        frame = data[i:i + frame_bytes]
        if len(frame) == frame_bytes and vad.is_speech(frame, SAMPLE_RATE):
            voice_frames += 1
            if voice_frames >= min_frames:
                return True
    return False


def get_device_id(device_setting, logger):
    # examples: None, MIC_AND_DESKTOP
    if device_setting is None:
        logger.info('transcribe_audio_with_feedback.py:110 get_device_id: device_setting is None')
        return None  # System-Default

    # 1. Dynamisch die ID der Brücke finden
    devices = sd.query_devices()
    pulse_id = next((i for i, d in enumerate(devices) if 'pulse' in d['name'].lower()), None)
    if pulse_id:
        return pulse_id

    # 2. Set address for this bridge
    # if settings.AUDIO_INPUT_DEVICE == 'MIC_AND_DESKTOP':
    #     os.environ["PULSE_SOURCE"] = "mic_and_desktop_Sink.monitor"
    #     device_id = pulse_id


    try:
        devices = sd.query_devices()
        for i, dev in enumerate(devices):
            if device_setting.lower() in dev['name'].lower():
                log4DEV(f'transcribe_audio_with_feedback.py: get_device_id: i: {i}',logger)
                # log4DEV("whats this?", logger)
                return i
    except (ValueError, TypeError):
        logger.info(f'ValueError: {ValueError}')
        logger.info(f'TypeError: {TypeError}')
        logger.info(f'transcribe_audio_with_feedback.py: get_device_id: device_setting: {device_setting}')
        return int(device_setting)
    return None






def transcribe_audio_with_feedback(logger, recognizer, LT_LANGUAGE
                                   , initial_silence_timeout
                                   , session_active_event
                                   , AUTO_ENTER_AFTER_DICTATION_global
                                   ):
    
    from scripts.py.func.audio_manager import speak_inclusive_fallback
    from .overlay.recording_overlay_manager import set_overlay_state

    last_toggle = 0
    ENABLE_WAKE_WORD = False

    manage_audio_routing(settings.AUDIO_INPUT_DEVICE, logger)

    if 'AUTO_ENTER_AFTER_DICTATION_global' not in globals():
        # catch a NameError before it happens.
        logger.warning("AUTO_ENTER_AFTER_DICTATION_global is not defined in the global scope.")


    # settings are read via DynamicSettings (settings object), which supports live reload
    initial_silence_timeout = settings.PRE_RECORDING_TIMEOUT
    SPEECH_PAUSE_TIMEOUT = settings.SPEECH_PAUSE_TIMEOUT
    ENABLE_WAKE_WORD = settings.ENABLE_WAKE_WORD

    suspend_flag = (Path("C:/tmp") if platform.system() == "Windows" else Path("/tmp")) / "sl5_aura" / "aura_vosk_suspended.flag"
    is_suspended = suspend_flag.exists()


    if not is_suspended or ENABLE_WAKE_WORD:
        unmute_microphone()


    AUTO_ENTER_AFTER_DICTATION_REGEX_APPS = settings.AUTO_ENTER_AFTER_DICTATION_REGEX_APPS
    if AUTO_ENTER_AFTER_DICTATION_REGEX_APPS != AUTO_ENTER_AFTER_DICTATION_global:
        AUTO_ENTER_AFTER_DICTATION_global = AUTO_ENTER_AFTER_DICTATION_REGEX_APPS
        AUTO_ENTER_FLAG_FILE = Path("/tmp/sl5_aura/sl5_auto_enter.flag")
        with open(AUTO_ENTER_FLAG_FILE, "w") as flag_f:
            flag_f.write(str(AUTO_ENTER_AFTER_DICTATION_REGEX_APPS))
        logger.info(f"AUTO_ENTER_AFTER_DICTATION_REGEX_APPS written to {AUTO_ENTER_FLAG_FILE}: {AUTO_ENTER_AFTER_DICTATION_REGEX_APPS}")
    logger.info(f"initial_timeout , timeout: {initial_silence_timeout} , {SPEECH_PAUSE_TIMEOUT}")
    logger.info(f"AUTO_ENTER_AFTER_DICTATION_REGEX_APPS = {AUTO_ENTER_AFTER_DICTATION_REGEX_APPS}")

    # scripts/py/func/transcribe_audio_with_feedback.py:262
    # --- NEU: VAD Initialisierung ---
    vad = webrtcvad.Vad()
    vad.set_mode(3)  # Mode 2 is more aggressive against laptop fan and background noise    
    FRAME_DURATION_MS = 30  # VAD arbeitet am besten mit 10, 20 oder 30 ms Frames
    FRAME_SIZE = int(SAMPLE_RATE * FRAME_DURATION_MS / 1000)
    FRAME_BYTES = FRAME_SIZE * 2  # int16 = 2 bytes per sample

    q = queue.Queue()
    # manual_stop_trigger = Path(TRIGGER_FILE_PATH)

    # In transcribe_audio_with_feedback.py

    # … (am Anfang der Funktion) …
    q = queue.Queue()

    def audio_callback(indata, frames, time2, status):
        """
        This function is called by the sounddevice library for each audio chunk.
        """
        if status:
            logger.warning(f"Audio status: {status}")

        # --- START OF THE CRITICAL FIX (YOUR IDEA) ---
        # If the session is supposed to be stopped, we don't stop the stream.
        # Instead, we feed it silence. This ensures a clean finalization.
        if not session_active_event.is_set():
            # Create a block of silence of the same size as the input data.
            silence = bytes(len(indata))
            q.put(silence)
        else:
            # If the session is active, put the real audio data into the queue.
            q.put(bytes(indata))
        # --- END OF THE CRITICAL FIX ---


    recognizer.SetWords(True)
    notify(f"Listening {LT_LANGUAGE}…", "Speak now. Will stop on silence.", "low", icon="media-record",
           replace_tag="transcription_status")


    is_speech_started = False

    current_timeout = initial_silence_timeout
    last_activity_time = time.time()  # Our independent activity clock.

    last_word_time = 0.0
    last_partial_text = ""

    last_overlay_suspended_state = None
    last_voice_time = 0.0
    wake_phantom_set = {w.lower() for w in WAKE_PHANTOM}

    max_recording_timeout = float(getattr(settings, "MAX_RECORDING_TIMEOUT", 60.0))
    _raw_wake_timeout = getattr(settings, "WAKE_WORD_MAX_RECORDING_TIMEOUT", 0)
    wake_word_max_recording_timeout = (
        float(_raw_wake_timeout) if _raw_wake_timeout else 0.0
    )    
    max_noise_only_duration = 3.5    
    session_start_time = time.time()
    
    
    # session_stopped_manually = False

    # If the script is running in a Continuous Integration environment (like GitHub Actions),
    # there is no audio hardware. We skip the entire recording part and yield a success message.
    if os.getenv('CI'):
        logger.info("CI environment detected. Skipping microphone-dependent recording.")
        logger.info("Yielding a test string to signal success.")
        yield ""
        return
    # Bestimme die Input-Rate basierend auf dem Device
    # py/func/transcribe_audio_with_feedback.py:215
    if settings.AUDIO_INPUT_DEVICE == 'MIC_AND_DESKTOP':
        input_rate = 48000  # Native Rate für virtuelle Sinks
        device_name = 'mic_and_desktop_Sink.monitor'
        os.environ["PULSE_SOURCE"] = device_name
    else:
        input_rate = 16000  # Standard für Mic/Vosk
        device_name = settings.AUDIO_INPUT_DEVICE


    device_id = get_device_id(device_name,logger)
    # logger.info(f"…/py/func/transcribe_audio_with_feedback.py:224 Using 🖥️ device name: {device_name} --> device_id: {device_id}")

    # 1.2.'26 11:53 Sun: increase the blocksize parameter to e.g. 16000 or 24000
    # 1.2.'26 11:53 Sun: was 4800 > 10600

    try:
        with sd.RawInputStream(samplerate=input_rate, blocksize=10600,
                               dtype='int16', channels=1, device=device_id,
                               callback=audio_callback):
            logger.info(f"Dictation Session started. Initial timeout: {current_timeout}s.")

            graceful_shutdown_initiated = False
            shutdown_initiated_time = None
            session_was_wake_or_persistent = ENABLE_WAKE_WORD
            transcribe_audio_with_feedback._debug_count = 0
            while True:
                try:

                    if not hasattr(transcribe_audio_with_feedback, '_debug_count'):
                        transcribe_audio_with_feedback._debug_count = 0

                    listen_persistent_flag = (Path("C:/tmp") if platform.system() == "Windows" else Path(
                        "/tmp")) / "sl5_aura" / "aura_vosk_listen_persistent.flag"

                    is_listen_persistent = listen_persistent_flag.exists()
                    if is_listen_persistent:
                        session_was_wake_or_persistent = True
     
                    logger.debug(f"Loop Top | Active: {session_active_event.is_set()} | Time Since Activity: {time.time() - last_activity_time:.2f}s")
                    try:

                        # py/func/transcribe_audio_with_feedback.py:242
                        raw_data = q.get(timeout=0.1)
                        data = _get_downsampled_data(raw_data, input_rate,logger)
                        # is_voice_active_in_chunk = _is_voice_active(data, vad, FRAME_BYTES,SAMPLE_RATE)


                        is_voice_active_in_chunk = _is_voice_active(data, vad, FRAME_BYTES,16000)
                        if is_voice_active_in_chunk and _is_voice_active(
                            data, vad, FRAME_BYTES, 16000, min_frames=3
                        ):
                            last_voice_time = time.time()
                            
                        # rms = np.sqrt(np.mean(np.frombuffer(data, dtype=np.int16).astype(np.float32) ** 2))
                        # if transcribe_audio_with_feedback._debug_count % 20 == 0:
                        #     logger.info(f"DEBUG: RMS={rms:.2f} | Rate={input_rate}")

                        # scripts/py/func/transcribe_audio_with_feedback.py:362
                        # is_listen_persistent verwenden?

                        suspend_flag = (Path("C:/tmp") if platform.system() == "Windows" else Path("/tmp")) / "sl5_aura" / "aura_vosk_suspended.flag"

                        is_suspended = suspend_flag.exists()
                        if is_suspended != last_overlay_suspended_state:
                            last_overlay_suspended_state = is_suspended
                            set_overlay_state(
                                "suspended" if is_suspended else "recording"
                            )


                        if not ENABLE_WAKE_WORD and is_suspended:
                            continue
                        is_speech_finalized = recognizer.AcceptWaveform(data)

                        # 2. IMMEDIATELY check the partial result (important for wake words!)

                        # if not vad.is_speech(frame):
                        #     continue

                        partial_result = json.loads(recognizer.PartialResult())
                        partial_text = partial_result.get('partial', '').lower()

                        suspend_flag = (Path("C:/tmp") if platform.system() == "Windows" else Path(
                            "/tmp")) / "sl5_aura" / "aura_vosk_suspended.flag"
                        is_suspended = suspend_flag.exists()


                        modus = 'toggle'
                        if modus == 'toggle' and ENABLE_WAKE_WORD:

                            WAKE_WORD = (settings.RECORDING_OVERLAY_WAKE_WORD_TEXT or 'teleskop').lower()

                            if any(w in partial_text.lower() for w in [WAKE_WORD, "tedesco", "cellist", "tennis" ]):
                                if time.time() - last_toggle > 2.0:  # 2 sec cooldown
                                    last_toggle = time.time()
                                    if is_suspended:
                                        suspend_flag.unlink(missing_ok=True)  # WAKE UP
                                        listen_persistent_flag.touch()
                                        logger.info("🚀 System ACTIVE (wake) — persistent listening enabled")
                                        # logger.info("🚀 System ACTIVE")
                                        speak_inclusive_fallback("Wake-Word", 'en-US')
                                    else:
                                        suspend_flag.touch()  # GO TO SLEEP
                                        logger.info("💤 System SUSPENDED")
                                        speak_inclusive_fallback("System SUSPENDED", 'en-US')
                                    recognizer.Reset()

                                    # Continue immediately (no need to yield or say "I'm awake")
                                    last_activity_time = time.time()
                                    last_partial_text = ""

                                    # speak_fallback(f"Wake-Word", 'de-DE')

                                    continue

                            if (
                                (ENABLE_WAKE_WORD or is_listen_persistent)
                                and not graceful_shutdown_initiated
                            ):
                                p_t_l = partial_text.lower()
                                since_voice = time.time() - last_voice_time
                                if (
                                    p_t_l.strip()
                                    and time.time() - last_activity_time > 5.0
                                    and len(p_t_l) < len(WAKE_WORD)
                                    and not p_t_l.strip().startswith("w")
                                ):
                                    recognizer.Reset()
                                    last_partial_text = ""
                                    continue
                                if _is_silence_phantom(
                                    p_t_l, since_voice, wake_phantom_set
                                ):
                                    recognizer.Reset()
                                    last_partial_text = ""
                                    continue

                        # If we are in "waiting mode" (e.g. checked by your suspend_flag)
                        # Einen BantusMein nächstes Wetter
                        if is_suspended and ENABLE_WAKE_WORD:
                            # We immediately check the partial result for the wake word 🌵
                            # "kakturs" or "telescope" - depending on how you pronounce it 🌵

                            if modus == 'remove suspend_flag only': # when using this mode: you need rules for start sleeping. mabe there: config/maps/wake-up/de-DE/FUZZY_MAP_pre.py:31
                                # 🌵
                                if "kakturs" in partial_text.lower() or "teleskop" in partial_text.lower():
                                    logger.info("🚀 Wake-Word erkannt! Aktiviere System…")

                                    # Delete flag file to make system work normally again
                                    suspend_flag.unlink(missing_ok=True)

                                    # IMPORTANT: Reset the recognizer so that the wake word
                                    # does not slip into the next text edition
                                    recognizer.Reset()

                                    # Continue immediately (no need to yield or say "I'm awake")
                                    last_activity_time = time.time()

                                    # speak_fallback(f"Wake-Word", 'de-DE')
                                    speak_inclusive_fallback("Wake-Word", 'en-US')

                                    continue




                        is_wake_phantom = (
                            (lambda t: _is_silence_phantom(
                                t,
                                (shutdown_initiated_time or time.time()) - last_voice_time,
                                wake_phantom_set,
                            ))
                            if session_was_wake_or_persistent
                            else None
                        )
                        
                        if is_speech_finalized:
                            last_activity_time = time.time()
                            last_partial_text = ""
                            text = _handle_final_result(
                                recognizer, logger, is_phantom=is_wake_phantom
                            )
                            
                            if text:
                                yield text
                        else:
                            
                            #partial_result = json.loads(recognizer.PartialResult())
                            
                            # Advance clock only when partial text changes.
                            current_partial = partial_result.get('partial', '').strip()
                            if current_partial and current_partial != last_partial_text:
                                last_partial_text = current_partial
                                last_word_time = time.time()
                                last_activity_time = time.time()
                            elif is_voice_active_in_chunk and (
                                last_word_time > 0.0
                                or time.time() - session_start_time < max_noise_only_duration
                            ):
                                last_activity_time = time.time()                                    
                                    
                            # Timeout-change when first activity
                            if not is_speech_started and (is_voice_active_in_chunk or partial_result.get('partial')):
                                is_speech_started = True
                                current_timeout = SPEECH_PAUSE_TIMEOUT

                                logger.info(
                                    f"Speech detected. Switched to main SPEECH_PAUSE_TIMEOUT: {current_timeout}s.")
                            # Finalize on SPEECH_PAUSE_TIMEOUT in wake-word mode.
                            if (
                                    (ENABLE_WAKE_WORD or is_listen_persistent)
                                    and not is_suspended
                                    and not graceful_shutdown_initiated
                                    and current_partial
                                    and time.time() - last_activity_time >= SPEECH_PAUSE_TIMEOUT
                            ):
                                last_partial_text = ""
                                last_activity_time = time.time()

                                text = _handle_final_result(
                                    recognizer, logger, use_final=True,
                                    is_phantom=is_wake_phantom,
                                )

                                if text:
                                    yield text

                    except queue.Empty:
                        pass
                    # --- Exit-Logik using VAD-Modus-Wechsel as fallback and also mute_microphone ---

                    # 1. Check whether manual stop was requested
                    if not session_active_event.is_set() and not graceful_shutdown_initiated:

                        success = mute_microphone()
                        if success:
                            logger.info("--- Test action completed. ---")

                        logger.info("Manual stop detected. Resetting activity clock for graceful shutdown.")

                        # --- HERE IS THE CHANGE YOU WANT ---
                        logger.info("Switching VAD mode to 1 (aggressive) for final voice detection.")
                        vad.set_mode(1)
                        # --- ENDE DER ÄNDERUNG ---

                        last_activity_time = time.time()
                        shutdown_initiated_time = last_activity_time
                        graceful_shutdown_initiated = True

                        if current_timeout > 2:
                            current_timeout = 2.0
                        logger.info(f"Graceful shutdown initiated. Final timeout set to {current_timeout}s.")

                    # 2. Check for timeout or hard safety limit


                    # Keep wake-word/persistent sessions alive until manual stop.
                    is_wake_or_persistent = (
                        ENABLE_WAKE_WORD or is_listen_persistent
                    ) and not graceful_shutdown_initiated
                    is_timed_out = (
                        not is_wake_or_persistent
                        and (time.time() - last_activity_time > current_timeout)
                    )
                    active_hard_limit = (
                        wake_word_max_recording_timeout
                        if is_wake_or_persistent
                        else max_recording_timeout
                    )
                    is_hard_limit_reached = (
                        not graceful_shutdown_initiated
                        and active_hard_limit > 0
                        and (time.time() - session_start_time > active_hard_limit)
                    )                    
                    
                    if is_hard_limit_reached or is_timed_out:
                        if is_suspended:
                            # log4DEV(f"is_suspended -> dont execute -> ty sleep and wait for active command", logger)
                            last_activity_time = time.time()
                        else:
                            #message1 = f"⏹️ Loop finished (timeout of {current_timeout:.1f}s reached)."
                            # message2 = "Is your Microphone off ? or Microphone muted?"
                            #logger.info(message1 + message2)
                            mute_microphone(logger, onlySound=True)

                            notify(f"⏹️ {LT_LANGUAGE}… OFF", "⏹️ {LT_LANGUAGE}… OFF", "low",
                                   icon="media-record",
                                   replace_tag="transcription_status")

                            # speak_inclusive_fallback(message2 , 'en-US')
                            # "Mute" sound: quick down-bending tone
                            break

                except queue.Empty:
                    pass

    finally:

        logger.info("Session has ended. Yielding final safety-net chunk.")
    
        final_chunk = json.loads(recognizer.FinalResult())
        final_text = (final_chunk.get('text') or '').strip()
        if final_text:
            silence_seconds = (shutdown_initiated_time or time.time()) - last_voice_time
            if session_was_wake_or_persistent and _is_silence_phantom(
                    final_text, silence_seconds, wake_phantom_set
            ):
                logger.debug(f"Filtered silence phantom final chunk: '{final_text}'")
            else:
                yield final_chunk.get('text')
