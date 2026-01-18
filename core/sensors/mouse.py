import time
from pynput import mouse

class MouseSensor:
    def __init__(self):
        self.moves = []

    def on_move(self, x, y):
        self.moves.append((x, y))

    def collect(self, duration):
        self.moves.clear()
        with mouse.Listener(on_move=self.on_move) as listener:
            time.sleep(duration)
            listener.stop()

    def features(self):
        return {
            "mouse_activity": len(self.moves)
        }

_sensor = MouseSensor()

def collect_mouse_features(window=1):
    _sensor.collect(window)
    return _sensor.features()