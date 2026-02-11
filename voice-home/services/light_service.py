from device_simulator.smart_light import SmartLight
from models import Database

class LightService:
    def __init__(self):
        self.light = SmartLight()
        self.db = Database()

    def turn_on(self):
        self.light.turn_on()
        self.db.log_action("light", "turn_on")

    def turn_off(self):
        self.light.turn_off()
        self.db.log_action("light", "turn_off")

    def get_status(self):
        return self.light.get_status()
