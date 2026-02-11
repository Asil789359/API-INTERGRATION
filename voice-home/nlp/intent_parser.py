class IntentParser:
    def __init__(self):
        self.intents = {
            "turn_on_light": ["turn on light", "turn on the light", "light on"],
            "turn_off_light": ["turn off light", "turn off the light", "light off"]
        }

    def parse(self, text):
        text_lower = text.lower()
        for intent, phrases in self.intents.items():
            for phrase in phrases:
                if phrase in text_lower:
                    return intent
        return None
