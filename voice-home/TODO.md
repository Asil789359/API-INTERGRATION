# TODO List for Offline Voice-Controlled Home Automation

## Phase 1: Simulated Device Control

- [x] Create project directory structure
- [x] Implement simulated devices (smart_light.py)
- [x] Create services for device control (light_service.py)
- [x] Build rule-based NLP for intent parsing (intent_parser.py)
- [x] Set up FastAPI API for command handling (main.py)
- [x] Integrate Vosk for offline STT (speech_to_text.py)
- [x] Integrate Porcupine for wake word detection (wake_word_detector.py)
- [x] Create main orchestrator script (voice_home.py)
- [x] Add SQLite for device states/logs (models.py)

## Followup Steps
- [x] Install dependencies (porcupine, vosk, fastapi, etc.)
- [ ] Test the system with simulated commands
- [ ] Expand to more devices/dashboard as needed
