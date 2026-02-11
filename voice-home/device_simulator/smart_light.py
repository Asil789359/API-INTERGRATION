class SmartLight:
    def __init__(self):
        self.status = "OFF"

    def turn_on(self):
        self.status = "ON"
        print("Light is ON")

    def turn_off(self):
        self.status = "OFF"
        print("Light is OFF")

    def get_status(self):
        return self.status
