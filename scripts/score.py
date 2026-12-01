"""Original procedural score. No third-party samples, melodies or recordings used."""
from pathlib import Path
import numpy as np,wave,subprocess
OUT=Path(__file__).resolve().parents[1]/'assets';sr=48000;t=np.arange(sr*22)/sr;a=np.zeros_like(t)
for i in range(44):
 u=t-i*.5;m=(u>=0)&(u<.48);v=u[m];root=[98,123.47,146.83,110][(i//8)%4];freq=root*[1,2,1.5,2.5][i%4];a[m]+=.12*np.sin(2*np.pi*freq*v)*np.exp(-7*v)*np.minimum(v/.012,1);a[m]+=.026*np.sin(2*np.pi*freq*2*v)*np.exp(-10*v)*np.minimum(v/.018,1)
for i,root in enumerate([98,123.47,146.83,110,98,123.47]):
 u=t-i*4;m=(u>=0)&(u<4);v=u[m];env=np.minimum(v/.6,1)*np.minimum((4-v)/.6,1);a[m]+=.055*env*(np.sin(2*np.pi*root*v)+.45*np.sin(2*np.pi*root*3*v)+.2*np.sin(2*np.pi*root*4*v))
for i in range(22):
 u=t-i;m=(u>=0)&(u<.25);v=u[m];a[m]+=.10*np.sin(2*np.pi*(55*v+18*(1-np.exp(-16*v))/16))*np.exp(-19*v)*np.minimum(v/.008,1)
a*=np.minimum(t/.4,1)*np.minimum((22-t)/1.2,1);path=OUT/'V02_original_score.wav'
with wave.open(str(path),'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(np.int16(np.clip(a,-1,1)*32767).tobytes())
for label in ['LinkedIn','Vertical']:subprocess.run(['ffmpeg','-y','-v','error','-i',str(OUT/f'V02_{label}_Silent.mp4'),'-i',str(path),'-c:v','copy','-c:a','aac','-b:a','192k','-t','22','-movflags','+faststart',str(OUT/f'V02_{label}_Music.mp4')],check=True)
