import time
from pynput import keyboard

class KeyboardSensor:
    def __init__(self):
        self.times = []
        self.backspaces = 0

    def on_press(self, key):
        self.times.append(time.time())
        if key == keyboard.Key.backspace:
            self.backspaces += 1

    def collect(self, duration):
        self.times.clear()
        self.backspaces = 0
        with keyboard.Listener(on_press=self.on_press) as listener:
            time.sleep(duration)
            listener.stop()

    def features(self):
        if len(self.times) < 2:
            return {
                "typing_rate": 0.0,
                "error_rate": 0.0
            }

        duration = self.times[-1] - self.times[0]
        return {
            "typing_rate": len(self.times) / max(duration, 1),
            "error_rate": self.backspaces / len(self.times)
        }

_sensor = KeyboardSensor()

def collect_keyboard_features(window=1):
    _sensor.collect(window)
    return _sensor.features()