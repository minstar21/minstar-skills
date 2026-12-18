from pathlib import Path
import json, math, subprocess, random
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
BASE=Path(__file__).parent
OUT=BASE/'artifacts'; OUT.mkdir(exist_ok=True)
T=json.loads((BASE/'task.json').read_text(encoding='utf-8-sig'))
FONT='C:/Windows/Fonts/malgun.ttf'; BOLD='C:/Windows/Fonts/malgunbd.ttf'
FF='<FFMPEG>'
POP='<PDFTOPPM>'
NAVY='#101E32'; WHITE='#F7F3E8'; GOLD='#F1CE85'; MUTED='#C2CDD9'
def font(s,b=False):return ImageFont.truetype(BOLD if b else FONT,s)
def text(d,xy,s,size=30,fill=WHITE,b=False):d.text(xy,s,font=font(size,b),fill=fill)
def sky(w,h):
 im=Image.new('RGB',(w,h),NAVY);d=ImageDraw.Draw(im)
 random.seed(73)
 for i in range(95):
  x=random.randrange(w);y=random.randrange(h);r=random.choice([1,1,2]);d.ellipse((x-r,y-r,x+r,y+r),fill='#7B91AB')
 return im
def orbit(d,cx,cy,r):
 for delta in [0,24,48]:d.arc((cx-r-delta,cy-r-delta,cx+r+delta,cy+r+delta),195,342,fill='#58758D',width=2)
 d.ellipse((cx+r*.65-8,cy-r*.7-8,cx+r*.65+8,cy-r*.7+8),fill=GOLD)
# poster: one dominant title, precise logistics below a celestial drawing
im=sky(1000,1400);d=ImageDraw.Draw(im)
text(d,(76,66),'공원에서 만나는 밤하늘',25,GOLD)
text(d,(70,133),'별빛 공원',85,b=True);text(d,(70,238),'천문 관찰회',85,b=True)
orbit(d,515,565,155)
d.ellipse((465,475,565,575),outline=GOLD,width=3)
d.line((485,575,437,662),fill=WHITE,width=5);d.line((545,575,593,662),fill=WHITE,width=5)
text(d,(76,704),'2027.04.17  ·  19:00',48,b=True)
text(d,(76,775),'솔빛공원 안내소 앞',38,b=True)
d.line((76,855,924,855),fill='#58758D',width=2)
text(d,(76,886),'70분 진행   /   24명 모집',31)
text(d,(76,941),'신청 마감  04.14',31,GOLD,b=True)
text(d,(76,1005),'준비물  개인 돗자리·겉옷',30)
text(d,(76,1062),'구름이 많거나 비가 오면',29)
text(d,(76,1105),'실내 천문 강의로 진행합니다.',29)
text(d,(76,1203),'신청  example.org/star-night',33,GOLD,b=True)
text(d,(76,1319),'합성 행사 자료 · 실제 행사 및 접수 안내가 아닙니다.',20,MUTED)
im.save(OUT/'poster.png',optimize=True)
# report: selectable type, single A4
pdfmetrics.registerFont(TTFont('Malgun',FONT));pdfmetrics.registerFont(TTFont('MalgunBold',BOLD))
c=canvas.Canvas(str(OUT/'status.pdf'),pagesize=A4);c.setTitle('천문 교육 운영 현황');c.setAuthor('');c.setSubject('합성 운영 자료')
W,H=A4
C='#172B3D';GREY='#56636E';ACC='#295D72'
def rt(x,y,s,size=11,b=False,col=C):
 c.setFillColor(col);c.setFont('MalgunBold' if b else 'Malgun',size);c.drawString(x,H-y,s)
def line(y):c.setStrokeColorRGB(.78,.81,.82);c.setLineWidth(.6);c.line(46,H-y,W-46,H-y)
rt(46,53,'운영 현황',10,True,ACC)
rt(46,94,T['report'],26,True)
rt(46,124,'전체 10건 중 6건이 종료되었으며, 종료 건 중 4건의 확인을 마쳤다.',11)
rt(46,145,'집계 기준일과 예산 단위는 원자료에 제시되지 않았다.',10,False,GREY)
line(165)
rt(46,196,'운영 실적',15,True)
for x,val,lab in [(46,'10건','전체'),(220,'6건','종료'),(393,'4건','종료 중 확인')]:
 rt(x,238,val,25,True,ACC);rt(x,263,lab,10,False,GREY)
rt(46,296,'종료율은 60.0%(6/10)이며, 종료 건의 확인율은 66.7%(4/6)이다.',11)
rt(46,318,'전체 10건 중 미종료는 4건이고, 종료 6건 중 미확인은 2건이다.',11)
line(340)
rt(46,371,'예산 집행',15,True)
rt(435,371,'단위 미제공',9,False,GREY)
rows=[('총예산','4,500'),('지급액','2,100'),('집행 약정액','700'),('잔액','1,700')]
for i,(a,b) in enumerate(rows):
 y=403+i*30
 rt(52,y,a,11,i==3);rt(433,y,b,11,i==3);line(y+10)
rt(46,535,'지급액 2,100과 집행 약정액 700, 잔액 1,700의 합계는 총예산과 같다.',10)
rt(46,557,'총예산 대비 지급 비율은 46.7%(2,100/4,500)이다.',10)
rt(46,600,'후속 조치',15,True)
rt(52,634,'항목',10,True);rt(160,634,'담당',10,True);rt(326,634,'기한',10,True);line(645)
rt(52,668,'T03',11);rt(160,668,'윤담당',11);rt(326,668,'미정',11)
rt(52,700,'T08',11);rt(160,700,'미정',11);rt(326,700,'미정',11);line(713)
rt(46,740,'T03의 기한과 T08의 담당·기한을 정하는 작업이 남아 있다.',10)
rt(46,786,'출처: 제공 운영 원자료(task.json) · 합성 자료',9,False,GREY)
rt(522,786,'1',9,False,GREY)
c.save()
subprocess.run([POP,'-scale-to','1400','-png','-singlefile',str(OUT/'status.pdf'),str(OUT/'status-preview')],check=True)
# video: 4 deliberately held information scenes, restrained moving orbit
scenes=[('별빛 공원\n천문 관찰회',['2027.04.17  19:00','솔빛공원 안내소 앞']),('함께 올려다보는\n공원의 밤하늘',['70분 진행 · 24명 모집','준비물  개인 돗자리·겉옷']),('구름이 많거나\n비가 오면',['실내 천문 강의로 진행합니다.','관찰회  2027.04.17  19:00']),('04.14까지\n신청하세요',['example.org/star-night','2027.04.17  19:00','솔빛공원 안내소 앞'])]
proc=subprocess.Popen([FF,'-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','12','-i','-','-an','-c:v','libx264','-preset','medium','-crf','25','-pix_fmt','yuv420p','-movflags','+faststart',str(OUT/'event.mp4')],stdin=subprocess.PIPE,stderr=subprocess.PIPE)
for n in range(192):
 t=n/12;idx=min(3,int(t/4));title,lines=scenes[idx]
 im=sky(720,1280);d=ImageDraw.Draw(im)
 text(d,(56,58),'별빛 공원 천문 관찰회',26,GOLD,b=True)
 text(d,(56,111),'2027.04.17  ·  19:00',25)
 orbit(d,405,440,185)
 angle=math.radians(220+t*3);x=405+185*math.cos(angle);y=440+185*math.sin(angle)
 d.ellipse((x-6,y-6,x+6,y+6),fill=GOLD)
 for j,s in enumerate(title.split('\n')):text(d,(52,600+j*78),s,52,WHITE,True)
 d.line((56,790,664,790),fill='#58758D',width=2)
 for j,s in enumerate(lines):text(d,(56,836+j*58),s,28,GOLD if idx==3 and j==0 else WHITE,j==0)
 for j in range(4):d.line((56+j*154,1120,190+j*154,1120),fill=GOLD if j==idx else '#58758D',width=4)
 text(d,(56,1174),'합성 행사 자료 · 실제 행사 안내가 아닙니다.',20,MUTED)
 proc.stdin.write(im.tobytes())
proc.stdin.close();err=proc.stderr.read();proc.wait()
if proc.returncode:raise RuntimeError(err.decode(errors='replace'))
for sec in [2,6,10,14]:
 subprocess.run([FF,'-y','-v','error','-ss',str(sec),'-i',str(OUT/'event.mp4'),'-frames:v','1','-update','1',str(OUT/f'frame-{sec:02d}s.png')],check=True)
subprocess.run([FF,'-v','error','-i',str(OUT/'event.mp4'),'-f','null','-'],check=True)
# Mechanical quality checks and actual contrast calculations.
def lum(h):
 vals=[int(h[i:i+2],16)/255 for i in (1,3,5)];vals=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in vals];return sum(a*b for a,b in zip(vals,[.2126,.7152,.0722]))
checks={}
for fg,bg in [(WHITE,NAVY),(GOLD,NAVY),(MUTED,NAVY),(C,'#FFFFFF'),(GREY,'#FFFFFF')]:checks[fg+'/'+bg]=(max(lum(fg),lum(bg))+.05)/(min(lum(fg),lum(bg))+.05)
(BASE/'checks.json').write_text(json.dumps({'contrast':checks,'artifact_bytes':sum(p.stat().st_size for p in OUT.iterdir()),'video':'720x1280, 12 fps, 192 frames, 16 seconds, no audio'},indent=2),encoding='utf-8')
print((BASE/'checks.json').read_text())
