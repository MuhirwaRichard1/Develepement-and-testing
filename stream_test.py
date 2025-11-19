import time
from RealtimeTTS import TextToAudioStream, CoquiEngine

def main():
    """
    This function initializes the CoquiEngine with the XTTSv2 model
    and streams a sample text.
    """
    print("Initializing CoquiEngine with XTTSv2 model...")
    
    # Initialize the CoquiEngine with the specified XTTSv2 model
    engine = CoquiEngine(model_name="tts_models/multilingual/multi-dataset/xtts_v2_1.1.0",
                          voice="female01.wav")
    
    # Initialize the TextToAudioStream with the engine
    stream = TextToAudioStream(engine)
    
    print("Starting to stream text...")
    
    # Text to be converted to speech
    text_to_stream = (
        "This is a real-time text to speech conversion using the XTTSv2 model. "
        "The audio should be streaming as the text is being processed."
    )
    
    # Feed the text to the stream and start playing
    stream.feed(text_to_stream)
    stream.play_async()
    
    # Keep the script running while the audio is playing
    while stream.is_playing():
        time.sleep(0.1)
        
    print("Streaming finished.")

if __name__ == "__main__":
    main()

