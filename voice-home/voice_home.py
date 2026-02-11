import sys
import os
sys.path.append(os.path.dirname(__file__))

from wakeword.wake_word_detector import WakeWordDetector
from stt.speech_to_text import SpeechToText
from nlp.intent_parser import IntentParser
from services.light_service import LightService

def main():
    # Initialize components
    # Note: Replace with actual access key and model paths
    wake_detector = WakeWordDetector(access_key="YOUR_PORCUPINE_ACCESS_KEY")
    stt = SpeechToText()
    intent_parser = IntentParser()
    light_service = LightService()

    try:
        while True:
            # Listen for wake word
            if wake_detector.listen_for_wake_word():
                # Transcribe speech
                text = stt.listen_and_transcribe(duration=5)
                print(f"Transcribed: {text}")

                # Parse intent
                intent = intent_parser.parse(text)
                print(f"Intent: {intent}")

                # Execute command
                if intent == "turn_on_light":
                    light_service.turn_on()
                elif intent == "turn_off_light":
                    light_service.turn_off()
                else:
                    print("Unknown intent")

    except KeyboardInterrupt:
        print("Stopping...")
    finally:
        wake_detector.close()

if __name__ == "__main__":
    main()
