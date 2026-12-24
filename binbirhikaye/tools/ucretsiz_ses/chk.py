import sys
from faster_whisper import WhisperModel
import librosa,numpy as np
from chatterbox.models.voice_encoder import VoiceEncoder
from safetensors.torch import load_file
import glob,os
ve=VoiceEncoder();ve.load_state_dict(load_file(glob.glob(os.path.expanduser("~/.cache/huggingface/hub/models--ResembleAI--chatterbox/snapshots/*/ve.safetensors"))[0]) if glob.glob(os.path.expanduser("~/.cache/huggingface/hub/models--ResembleAI--chatterbox/snapshots/*/ve.safetensors")) else __import__("torch").load(glob.glob(os.path.expanduser("~/.cache/huggingface/hub/models--ResembleAI--chatterbox/snapshots/*/ve.pt"))[0],map_location="cpu",weights_only=True));ve.eval()
e=lambda f:ve.embeds_from_wavs([librosa.load(f,sr=16000)[0]],sample_rate=16000)[0]
r=e("ref.wav");m=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=4)
for f in sys.argv[1:]:
    x=e(f);sim=float(x@r/np.linalg.norm(x)/np.linalg.norm(r))
    s,_=m.transcribe(f,language="tr",beam_size=5);print(f,round(sim,3),round(librosa.get_duration(path=f),1),"|"," ".join(y.text.strip() for y in s))
