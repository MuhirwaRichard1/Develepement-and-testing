from TTS.api import TTS
import sounddevice as sd
import numpy as np
import queue
import threading

# Initialize TTS
tts = TTS(model_name="tts_models/en/ljspeech/tacotron2-DDC", progress_bar=False, gpu=False)

# Global queue for streaming audio
audio_queue = queue.Queue()

def play_audio_stream():
    """Continuously play audio from queue"""
    while True:
        wav = audio_queue.get()
        if wav is None:  # End signal
            break
        # Convert to int16
        wav_np = np.array(wav, dtype=np.float32)
        wav_int16 = (wav_np * 32767).astype(np.int16)
        sd.play(wav_int16, samplerate=22050, blocking=True)

def stream_tts(text):
    """Stream TTS in chunks"""
    # Split text into smaller chunks for near real-time playback
    chunks = text.split(". ")
    for chunk in chunks:
        if chunk.strip():
            wav = tts.tts(chunk)
            audio_queue.put(wav)

def interactive_stream_mode():
    """Interactive streaming loop"""
    print("Interactive TTS ready! Type text and press Enter (or 'quit' to exit):")

    # Start audio playback thread
    threading.Thread(target=play_audio_stream, daemon=True).start()

    while True:
        text = input("\n> ")
        if text.lower() in ['quit', 'exit', 'q']:
            audio_queue.put(None)  # send stop signal
            break
        if text.strip():
            print("Speaking...")
            stream_tts(text)


# Run interactive mode
interactive_stream_mode()
