import sys, torch, numpy as np, soundfile as sf
from transformers import AutoProcessor, MusicgenForConditionalGeneration
torch.manual_seed(int(sys.argv[3]) if len(sys.argv)>3 else 7)
proc = AutoProcessor.from_pretrained("facebook/musicgen-small")
model = MusicgenForConditionalGeneration.from_pretrained("facebook/musicgen-small")
inp = proc(text=[sys.argv[2]], padding=True, return_tensors="pt")
audio = model.generate(**inp, do_sample=True, guidance_scale=3.0, max_new_tokens=int(float(sys.argv[4])*50) if len(sys.argv)>4 else 1450)
sr = model.config.audio_encoder.sampling_rate
sf.write(sys.argv[1], audio[0,0].numpy(), sr); print("ok", sr, audio.shape)
