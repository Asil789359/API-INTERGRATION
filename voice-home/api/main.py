from fastapi import FastAPI
from services.light_service import LightService

app = FastAPI(title="Voice Home Automation API")

light_service = LightService()

@app.get("/")
def read_root():
    return {"message": "Voice Home Automation API"}

@app.post("/command")
def execute_command(command: str):
    # Simple command handling, later integrate with NLP
    if command.lower() == "turn on light":
        light_service.turn_on()
        return {"status": "Light turned on"}
    elif command.lower() == "turn off light":
        light_service.turn_off()
        return {"status": "Light turned off"}
    else:
        return {"status": "Unknown command"}

@app.get("/status/light")
def get_light_status():
    return {"status": light_service.get_status()}
