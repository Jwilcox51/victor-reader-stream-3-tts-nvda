import os
import ctypes
import ui
from scriptHandler import script
import globalPluginHandler

ADDON_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOICES = {
    "female": ("Stream 3 female Acapela voice", os.path.join(ADDON_DIR, "samples", "female.mp3")),
    "male": ("Stream 3 male Acapela voice", os.path.join(ADDON_DIR, "samples", "male.mp3")),
    "espeak": ("Stream 3 eSpeak NG voice", os.path.join(ADDON_DIR, "samples", "espeak.mp3")),
}
_alias = "victorReaderStream3TTS"

def _play(key):
    name, path = VOICES[key]
    if not os.path.isfile(path):
        ui.message(f"{name} sample not included yet. Send the third-generation Stream video.")
        return
    winmm = ctypes.windll.winmm
    winmm.mciSendStringW(f'close {_alias}', None, 0, None)
    winmm.mciSendStringW(f'open "{path}" type mpegvideo alias {_alias}', None, 0, None)
    winmm.mciSendStringW(f'play {_alias}', None, 0, None)
    ui.message(f"Playing {name}")

class GlobalPlugin(globalPluginHandler.GlobalPlugin):
    @script(description="Play Stream 3 female voice sample", gesture="kb:NVDA+alt+f")
    def script_female(self, gesture):
        _play("female")

    @script(description="Play Stream 3 male voice sample", gesture="kb:NVDA+alt+m")
    def script_male(self, gesture):
        _play("male")

    @script(description="Play Stream 3 eSpeak NG voice sample", gesture="kb:NVDA+alt+e")
    def script_espeak(self, gesture):
        _play("espeak")

    @script(description="Stop sample", gesture="kb:NVDA+alt+0")
    def script_stop(self, gesture):
        ctypes.windll.winmm.mciSendStringW(f'close {_alias}', None, 0, None)
        ui.message("Stopped")
