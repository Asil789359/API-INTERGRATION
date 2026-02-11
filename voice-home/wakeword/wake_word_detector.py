import pvporcupine
import pyaudio
import struct

class WakeWordDetector:
    def __init__(self, access_key, keyword_path="hey_jarvis.ppn"):
        # Initialize Porcupine with access key and keyword file
        self.porcupine = pvporcupine.create(access_key=access_key, keyword_paths=[keyword_path])
        self.pa = pyaudio.PyAudio()
        self.audio_stream = self.pa.open(
            rate=self.porcupine.sample_rate,
            channels=1,
            format=pyaudio.paInt16,
            input=True,
            frames_per_buffer=self.porcupine.frame_length
        )

    def listen_for_wake_word(self):
        print("Listening for wake word...")
        while True:
            pcm = self.audio_stream.read(self.porcupine.frame_length)
            pcm = struct.unpack_from("h" * self.porcupine.frame_length, pcm)
            keyword_index = self.porcupine.process(pcm)
            if keyword_index >= 0:
                print("Wake word detected!")
                return True

    def close(self):
        self.audio_stream.close()
        self.pa.terminate()
        self.porcupine.delete()
