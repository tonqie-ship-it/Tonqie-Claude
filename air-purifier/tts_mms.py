# Malay TTS for the temporary voiceover (facebook/mms-tts-zlm via transformers). Usage: python3 -I tts_mms.py _vo/tts/vo-tts.json _vo/tts 1.12
import sys, json, torch, numpy as np, soundfile as sf
from transformers import VitsModel, AutoTokenizer
# usage: tts_mms.py lines.json outdir  (lines.json: {"name": "text", ...})
lines = json.load(open(sys.argv[1])); out = sys.argv[2]
tok = AutoTokenizer.from_pretrained("facebook/mms-tts-zlm")
m = VitsModel.from_pretrained("facebook/mms-tts-zlm").eval()
m.config.speaking_rate = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
m.noise_scale = 0.6
torch.manual_seed(7)
for k, t in lines.items():
    with torch.no_grad():
        w = m(**tok(t.lower(), return_tensors="pt")).waveform[0].numpy()
    sf.write(f"{out}/{k}.wav", w, m.config.sampling_rate)
    print(k, round(len(w)/m.config.sampling_rate, 2))
