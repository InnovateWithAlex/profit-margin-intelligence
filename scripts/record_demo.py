"""22s native portrait masters from real browser interactions, sampled states. Local HTTP by default."""
from browser_support import *
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
import tempfile,subprocess
OUT=ROOT/'assets';OUT.mkdir(exist_ok=True)
def font(size,bold=False):
 for path in ['C:/Windows/Fonts/arialbd.ttf' if bold else 'C:/Windows/Fonts/arial.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']:
  if Path(path).exists():return ImageFont.truetype(path,size)
 return ImageFont.load_default(size=size)
def title(path,w,h,kind):
 im=Image.new('RGB',(w,h),'#f0f3f7');d=ImageDraw.Draw(im)
 for i in range(h):
  t=i/h;d.line((0,i,w,i),fill=(int(224+20*t),int(233+15*t),int(250-3*t)))
 d.rounded_rectangle((44,44,w-44,h-44),radius=25,outline='#c7d4e7',width=2)
 for i in range(3):d.rounded_rectangle((76+i*19,112-i*10,89+i*19,128),radius=3,fill='#2454c5')
 d.text((150,95),'APP STUDIO  /  BUILD. SHOW. SHARE.',font=font(25,True),fill='#14243b');d.text((76,160),'02  /  COMMERCIAL INTELLIGENCE',font=font(22),fill='#2454c5')
 y=int(h*.27)
 if kind=='hook':
  for line,size,colour in [('A 10% price cut.',75,'#14243b'),('A 67% profit drop.',66,'#b73749'),('How much more',62,'#14243b'),('must you sell?',62,'#14243b')]:
   d.text((76,y),line,font=font(size,True),fill=colour);y+=size+23
  d.text((76,y+35),'Illustrative scenario · unchanged volume and costs',font=font(25),fill='#5d6e82')
 elif kind=='code':
  d.text((76,y),'The logic behind the visual.',font=font(48,True),fill='#14243b');y+=100;d.rounded_rectangle((70,y,w-70,y+390),radius=18,fill='#14243b')
  lines=[l.strip() for l in (ROOT/'app/model.py').read_text().splitlines() if l.strip().startswith(('unit = s.price','revenue = s.price','variable = s.variable','contribution = unit','profit = contribution'))]
  for i,l in enumerate(lines):d.text((100,y+35+i*56),l,font=font(30),fill='#dbe9ff')
  d.text((76,y+425),'Python · Decimal · verified calculations',font=font(27),fill='#5d6e82')
 else:
  for line in ['Build.','Show.','Share.']:d.text((76,y),line,font=font(100,True),fill='#2454c5' if line=='Share.' else '#14243b');y+=120
  d.text((76,y+20),'PROFIT & MARGIN INTELLIGENCE / V02',font=font(27,True),fill='#14243b');d.text((76,y+72),'Source-code release pending approval.',font=font(26),fill='#5d6e82')
 d.text((76,h-120),'ALPINE INTELLIGENCE  /  SYNTHETIC DATA',font=font(22),fill='#5d6e82');im.save(path)
def render(browser,label,w,h):
 with tempfile.TemporaryDirectory() as td:
  td=Path(td);entries=[]
  for kind in ['hook','code','end']:title(td/f'{kind}.png',w,h,kind)
  entries.append((td/'hook.png',3));page=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=1);open_app(page);ready(page,15000);page.click('#studio-toggle');page.wait_for_timeout(200)
  def shot(name,dur):
   path=td/f'{name}.png';page.screenshot(path=str(path));entries.append((path,dur))
  shot('baseline',3)
  for button,profit,name in [('#discount',5000,'discount'),('#apply',15020,'recovery')]:
   page.click(button);page.wait_for_function("p=>document.body.dataset.ready==='true'&&Number(document.body.dataset.profit)===p",arg=profit)
   for i in range(4):shot(f'{name}{i}',.12);page.wait_for_timeout(45)
   ready(page,profit);shot(name,4.52)
  page.close();entries.extend([(td/'code.png',3),(td/'end.png',3)])
  concat=td/'frames.txt';concat.write_text(''.join(f"file '{f.as_posix()}'\nduration {d}\n" for f,d in entries)+f"file '{entries[-1][0].as_posix()}'\n")
  subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',str(concat),'-vf','fps=30,format=yuv420p','-t','22','-c:v','libx264','-threads','2','-preset','fast','-crf','20','-movflags','+faststart',str(OUT/f'V02_{label}_Silent.mp4')],check=True);print(label,'rendered 22s')
if __name__=='__main__':
 with sync_playwright() as p:
  b=launch(p)
  for label,w,h in [('LinkedIn',1080,1350),('Vertical',1080,1920)]:render(b,label,w,h)
  b.close()
