"""Mix a captured Rive event log with 24 fps native scene renders."""
from pathlib import Path
import array, re, subprocess, wave
root = Path(__file__).resolve().parents[1]
build = root/'build'
events = (build/'capture.log').read_text()
samples = {}
for scene,seconds in [('match',6),('street',12)]:
    mix = [0.0]*(48000*seconds)
    for frame,name,gain in re.findall(r'SFX '+scene+r' (\d+) (\w+) ([0-9.]+)',events):
        if name not in samples:
            source = next((root/'assets').glob(name+'.*'))
            samples[name] = array.array('h',subprocess.check_output(['ffmpeg','-loglevel','error','-i',source,'-ar','48000','-ac','1','-f','s16le','-']))
        start = int(frame)*2000
        for i,sample in enumerate(samples[name][:len(mix)-start],start):
            mix[i] += sample*float(gain)
    peak = max(map(abs,mix))
    assert 0 < peak < 32768,peak
    with wave.open(str(build/(scene+'.wav')),'wb') as out:
        out.setparams((1,2,48000,0,'NONE',''))
        out.writeframes(array.array('h',map(round,mix)).tobytes())
    print(scene,'peak',round(peak/32768,3))
    if (build/(scene+'.mp4')).exists():
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',build/(scene+'.mp4'),'-i',build/(scene+'.wav'),'-c:v','copy','-c:a','aac','-b:a','128k','-movflags','+faststart',root/'design'/(scene+'.mp4')],check=True)
