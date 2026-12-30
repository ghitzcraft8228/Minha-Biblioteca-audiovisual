from io import BytesIO
import os
from pathlib import Path

import cv2
import fluidsynth
import mido
import numpy as np
from PIL import Image, ImageFont
import pretty_midi
import soundfile

midi = mido.MidiFile()
pista = midi.add_track()
pista.append(mido.Message("note_on", note=60, velocity=64))
pista.append(mido.Message("note_off", note=60, time=240))
dados = BytesIO()
midi.save(file=dados)
dados.seek(0)
assert mido.MidiFile(file=dados).tracks[0][1].time == 240
dados.seek(0)
assert pretty_midi.PrettyMIDI(dados).instruments[0].notes[0].pitch == 60

wav = BytesIO()
soundfile.write(wav, np.zeros((480, 2)), 48000, format="WAV")
wav.seek(0)
amostras, taxa = soundfile.read(wav)
assert amostras.shape == (480, 2) and taxa == 48000 and not amostras.any()

banco = os.environ.get("SOUNDFONT", "/usr/share/sounds/sf2/TimGM6mb.sf2")
sintetizador = fluidsynth.Synth()
try:
    assert sintetizador.sfload(banco) >= 0, banco
finally:
    sintetizador.delete()

imagem = np.array(Image.new("RGB", (8, 4)))
assert cv2.cvtColor(imagem, cv2.COLOR_RGB2GRAY).shape == (4, 8)
fontes = Path(__file__).resolve().parents[1] / ".ambientes" / "fontes"
if fontes.is_dir():
    for arquivo in (
        "inter/Inter_400Regular.ttf", "inter/Inter_700Bold.ttf",
        "dm-sans/DMSans_400Regular.ttf", "dm-sans/DMSans_700Bold.ttf",
        "fraunces/Fraunces_700Bold.ttf", "caveat/Caveat_700Bold.ttf",
    ):
        assert ImageFont.truetype(fontes / arquivo, 16).getlength("Áudio") > 0
print("MIDI, WAV, FluidSynth/SoundFont, Pillow e OpenCV: OK")
