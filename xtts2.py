# OPTION 2
#==============================================================================================================================================================================================
from TTS.api import TTS
import sounddevice as sd
import numpy as np
import re

# Initialize TTS
tts = TTS(model_name="tts_models/en/ljspeech/tacotron2-DDC", progress_bar=False, gpu=False)

def stream_sentences(text):
    # Split text into sentences
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    for sentence in sentences:
        # Generate audio for each sentence
        wav = tts.tts(sentence)
        wav_np = np.array(wav, dtype=np.float32)
        
        # Play immediately
        sd.play(wav_np, samplerate=22050)
        sd.wait()  # Wait for this sentence to finish before starting next

def interactive_stream_mode():
    """Interactive streaming - type and hear immediately"""
    print("Interactive TTS ready! Type text and press Enter (or 'quit' to exit):")

    while True:
        text = input("\n> ")
        if text.lower() in ['quit', 'exit', 'q']:
            break

        if text.strip():
            print("Speaking ")
            stream_sentences(text)

# Usage
text = "But wait, the error is in the RealtimeTTS library. Let's check the RealtimeTTS documentation or code to see if the CoquiEngine has been updated. Alternatively, we can try to use the Coqui TTS without the RealtimeTTS library for real-time streaming by generating sentence-by-sentence and playing them with sounddevice, as in the original code.Since the original code worked (without real-time streaming), we can stick to that if real-time is not strictly required. However, the user wants real-time streaming. The original code waits for each sentence to finish before generating the next, which is not real-time. Let's reconsider: the error is because the RealtimeTTS library's CoquiEngine might be outdated or incompatible. I propose we use the SystemEngine for now if the user is on Windows (which has built-in TTS) or use the OpenAIEngine if the user has an API key. But note: the user might not have these. Alternatively, we can try to fix the CoquiEngine by updating the RealtimeTTS library or the TTS library. Since we cannot control the user's environment, let's try to use the SystemEngine!"
interactive_stream_mode()
stream_sentences(text)