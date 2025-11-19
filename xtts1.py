# from TTS.api import TTS

# # Replace model_name with one of the available pre-trained models
# tts = TTS(model_name="tts_models/en/ljspeech/tacotron2-DDC", progress_bar=True, gpu=False)
# tts.tts_to_file(text="Hello, this is pepper welcom to the robotics. we teach robotics and cultural sensitive manner. We also teach robotics manipulation with lynx motion robots and also mobile robotics navigation with roomba!", file_path="output.wav")

# STREAMING OPTION 1
from TTS.api import TTS
import pygame
import io
import numpy as np
from scipy.io import wavfile

# Initialize TTS
tts = TTS(model_name="tts_models/en/ljspeech/tacotron2-DDC", progress_bar=False, gpu=False)

# Initialize pygame mixer
pygame.mixer.init(frequency=22050, size=-16, channels=1, buffer=512)

def stream_tts(text):
    # Generate audio to memory
    wav = tts.tts(text)
    
    # Convert to numpy array and scale
    wav_np = np.array(wav, dtype=np.float32)
    wav_int16 = (wav_np * 32767).astype(np.int16)
    
    # Create a BytesIO buffer
    buffer = io.BytesIO()
    wavfile.write(buffer, 22050, wav_int16)
    buffer.seek(0)
    
    # Play immediately
    pygame.mixer.music.load(buffer)
    pygame.mixer.music.play()
    
    # Wait for playback to complete
    while pygame.mixer.music.get_busy():
        pygame.time.wait(100)

def interactive_stream_mode():
    """Interactive streaming - type and hear immediately"""
    print("Interactive TTS ready! Type text and press Enter (or 'quit' to exit):")

    while True:
        text = input("\n> ")
        if text.lower() in ['quit', 'exit', 'q']:
            break

        if text.strip():
            print("Speaking ")
            stream_tts(text)


# Usage
text = "But wait, the error is in the RealtimeTTS library. Let's check the RealtimeTTS documentation or code to see if the CoquiEngine has been updated. Alternatively, we can try to use the Coqui TTS without the RealtimeTTS library for real-time streaming by generating sentence-by-sentence and playing them with sounddevice, as in the original code.Since the original code worked (without real-time streaming), we can stick to that if real-time is not strictly required. However, the user wants real-time streaming. The original code waits for each sentence to finish before generating the next, which is not real-time. Let's reconsider: the error is because the RealtimeTTS library's CoquiEngine might be outdated or incompatible. I propose we use the SystemEngine for now if the user is on Windows (which has built-in TTS) or use the OpenAIEngine if the user has an API key. But note: the user might not have these. Alternatively, we can try to fix the CoquiEngine by updating the RealtimeTTS library or the TTS library. Since we cannot control the user's environment, let's try to use the SystemEngine!"
interactive_stream_mode()
stream_tts(text)



