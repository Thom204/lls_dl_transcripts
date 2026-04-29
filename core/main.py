from typing import Optional
from pyaudio import PyAudio, paInt16
from vosk import Model, KaldiRecognizer
import json, wave

MODEL_PATH = "vosk-model-en-us"
TEST_AUDIO = "test.wav"

model = Model(MODEL_PATH)
rec = KaldiRecognizer(model, 160000)    #model, sample_rate


with wave.open(TEST_AUDIO, "rb") as wf:
    assert wf.getnchannels() == 1,      "❌ Debe ser mono"
    assert wf.getsampwidth() == 2,      "❌ Debe ser 16-bit"
    assert wf.getframerate() == 16000,  "❌ Debe ser 16000Hz"

    print("▶️  Transcribiendo...\n")
    while True:
        data = wf.readframes(4000)
        if len(data) == 0:
            break
        if rec.AcceptWaveform(data):
            result = json.loads(rec.Result())
            print("✅", result["text"])

    final = json.loads(rec.FinalResult())
    print("✅ FINAL:", final["text"])
