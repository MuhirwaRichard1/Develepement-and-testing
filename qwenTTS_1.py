
from RealtimeTTS import TextToAudioStream, CoquiEngine
import time

def setup_xtts_streaming():
    """Setup XTTS v2 streaming with RealtimeTTS"""
    
    # Initialize the Coqui Engine with XTTS v2
    engine = CoquiEngine(
        model_name="tts_models/multilingual/multi-dataset/xtts_v2",
        voice="voice.wav",  # Optional: path to reference voice file for cloning
        language="en"  # Supported: en, es, fr, de, it, pt, pl, tr, ru, nl, cs, ar, zh-cn, ja, hu, ko
    )
    
    # Create the streaming object
    stream = TextToAudioStream(engine)
    
    return stream

def stream_text_realtime(text, voice_file=None):
    """Stream text with real-time XTTS v2"""
    
    # Setup engine with optional voice cloning
    engine_config = {
        "model_name": "tts_models/multilingual/multi-dataset/xtts_v2",
        "language": "en"
    }
    
    if voice_file:
        engine_config["voice"] = voice_file
    
    engine = CoquiEngine(**engine_config)
    stream = TextToAudioStream(engine)
    
    print("Starting real-time TTS streaming...")
    print("Text:", text[:100] + "..." if len(text) > 100 else text)
    
    # Feed text and play immediately
    stream.feed(text)
    stream.play_async()  # Non-blocking playback
    
    # Wait for completion
    while stream.is_playing():
        time.sleep(0.1)
    
    print("Streaming completed!")

def interactive_streaming():
    """Interactive streaming - type and hear immediately"""
    
    print("Setting up XTTS v2 streaming engine...")
    engine = CoquiEngine(
        model_name="tts_models/multilingual/multi-dataset/xtts_v2",
        language="en"
    )
    stream = TextToAudioStream(engine)
    
    print("Interactive TTS ready! Type text and press Enter (or 'quit' to exit):")
    
    while True:
        try:
            text = input("\n> ")
            if text.lower() in ['quit', 'exit', 'q']:
                break
            
            if text.strip():
                print("Speaking...")
                stream.feed(text)
                stream.play_async()
                
                # Wait for completion before next input
                while stream.is_playing():
                    time.sleep(0.1)
                    
        except KeyboardInterrupt:
            print("\nStopping...")
            break
    
    print("Goodbye!")

def sentence_streaming(text):
    """Stream sentence by sentence for ultra-low latency"""
    import re
    
    engine = CoquiEngine(
        model_name="tts_models/multilingual/multi-dataset/xtts_v2",
        language="en"
    )
    stream = TextToAudioStream(engine)
    
    # Split into sentences
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    print(f"Streaming {len(sentences)} sentences...")
    
    for i, sentence in enumerate(sentences, 1):
        print(f"Sentence {i}: {sentence}")
        
        # Feed sentence and play immediately
        stream.feed(sentence)
        stream.play_async()
        
        # Wait for this sentence to complete
        while stream.is_playing():
            time.sleep(0.1)

def voice_cloning_stream(text, reference_voice_path):
    """Stream with voice cloning using a reference audio file"""
    
    print(f"Setting up voice cloning with: {reference_voice_path}")
    
    engine = CoquiEngine(
        model_name="tts_models/multilingual/multi-dataset/xtts_v2",
        voice=reference_voice_path,  # Path to reference voice (6+ seconds)
        language="en"
    )
    stream = TextToAudioStream(engine)
    
    print("Voice cloning ready! Starting playback...")
    stream.feed(text)
    stream.play_async()
    
    while stream.is_playing():
        time.sleep(0.1)
    
    print("Voice cloning completed!")

if __name__ == "__main__":
    # Example usage
    sample_text = "But wait, the error is in the RealtimeTTS library. Let's check the RealtimeTTS documentation or code to see if the CoquiEngine has been updated. Alternatively, we can try to use the Coqui TTS without the RealtimeTTS library for real-time streaming by generating sentence-by-sentence and playing them with sounddevice, as in the original code.Since the original code worked (without real-time streaming), we can stick to that if real-time is not strictly required. However, the user wants real-time streaming. The original code waits for each sentence to finish before generating the next, which is not real-time. Let's reconsider: the error is because the RealtimeTTS library's CoquiEngine might be outdated or incompatible. I propose we use the SystemEngine for now if the user is on Windows (which has built-in TTS) or use the OpenAIEngine if the user has an API key. But note: the user might not have these. Alternatively, we can try to fix the CoquiEngine by updating the RealtimeTTS library or the TTS library. Since we cannot control the user's environment, let's try to use the SystemEngine!"
    
    print("Choose streaming mode:")
    print("1. Basic streaming")
    print("2. Interactive mode")
    print("3. Sentence-by-sentence streaming")
    print("4. Voice cloning (requires reference audio file)")
    
    try:
        choice = input("Enter choice (1-4): ").strip()
        
        if choice == "1":
            stream_text_realtime(sample_text)
        elif choice == "2":
            interactive_streaming()
        elif choice == "3":
            sentence_streaming(sample_text)
        elif choice == "4":
            voice_file = input("Enter path to reference voice file: ").strip()
            voice_cloning_stream(sample_text, voice_file)
        else:
            print("Invalid choice, using basic streaming")
            stream_text_realtime(sample_text)
            
    except Exception as e:
        print(f"Error: {e}")
        print("\nMake sure you've installed: pip install realtimetts[coqui]")