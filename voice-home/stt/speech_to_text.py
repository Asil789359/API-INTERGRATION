import vosk
import json
import pyaudio

class SpeechToText:
    def __init__(self, model_path="model"):
        # Load Vosk model (download and place in 'model' directory)
        self.model = vosk.Model(model_path)
        self.recognizer = vosk.KaldiRecognizer(self.model, 16000)

    def listen_and_transcribe(self, duration=5):
        # Record audio for 'duration' seconds and transcribe
        p = pyaudio.PyAudio()
        stream = p.open(format=pyaudio.paInt16, channels=1, rate=16000, input=True, frames_per_buffer=8000)
        stream.start_stream()

        print("Listening...")
        data = stream.read(int(16000 * duration))
        stream.stop_stream()
        stream.close()
        p.terminate()

        if self.recognizer.AcceptWaveform(data):
            result = json.loads(self.recognizer.Result())
            return result.get("text", "")
        else:
            return ""
