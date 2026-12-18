import json, math, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
P=Path(__file__).parent; A=P/'artifacts'; A.mkdir(exist_ok=True)
t=json.loads((P/'task.json').read_text(encoding='utf-8-sig'))
FONT='C:/Windows/Fonts/malgun.ttf'; BOLD='C:/Windows/Fonts/malgunbd.ttf'
FF='<FFMPEG>'
POP='<PDFTOPPM>'
cream='#F6F2E8'; ink='#233D36'; rust='#983F2E'; pale='#D8E1D5'
def font(n,b=False): return ImageFont.truetype(BOLD if b else FONT,n)
def txt(d,xy,s,n=30,c=ink,b=False): d.text(xy,s,font=font(n,b),fill=c)
def stitch(d,box,color=rust):
 x,y,w,h=box
 d.rounded_rectangle((x,y,x+w,y+h),radius=32,fill=pale)
 for a in range(x+20,x+w-15,26):
  d.line((a,y+15,a+12,y+15),fill=color,width=3); d.line((a,y+h-15,a+12,y+h-15),fill=color,width=3)
 for a in range(y+32,y+h-25,26):
  d.line((x+15,a,x+15,a+12),fill=color,width=3); d.line((x+w-15,a,x+w-15,a+12),fill=color,width=3)
 # repaired seam and visible needle
 for a in range(x+48,x+w-50,23): d.line((a,y+h//2-16,a+14,y+h//2+16),fill=rust,width=5)
 d.line((x+w-130,y+48,x+w-210,y+h-36),fill=ink,width=5)
 d.ellipse((x+w-140,y+57,x+w-131,y+79),outline=cream,width=2)
im=Image.new('RGB',(1000,1400),cream); d=ImageDraw.Draw(im)
txt(d,(68,56),'생활 속 작은 실천 · 수선 교실',25,rust,True)
txt(d,(64,119),'오래 쓰는 물건',67,b=True); txt(d,(64,204),'수선 교실',80,b=True)
stitch(d,(68,326,864,297))
txt(d,(68,660),'2027.05.22  10:30',52,b=True)
txt(d,(68,733),t['place'],37,b=True)
d.line((68,802,932,802),fill=ink,width=2)
for y,l,v in [(829,'교육 시간','100분'),(888,'모집 인원','18명'),(947,'신청 마감','05.19'),(1006,'준비물','수선할 옷 1벌·필기도구')]:
 txt(d,(68,y),l,27); txt(d,(273,y),v,30,b=True)
txt(d,(68,1095),t['rain'],27)
d.rectangle((68,1160,932,1285),fill=ink)
txt(d,(96,1176),'신청 안내',25,cream); txt(d,(96,1215),t['url'],37,cream,True)
txt(d,(68,1331),'합성자료 · 행사 및 신청 정보는 예시입니다.',21)
im.save(A/'poster.png')
# A4 report
pdfmetrics.registerFont(TTFont('KR',FONT)); pdfmetrics.registerFont(TTFont('KRB',BOLD))
c=canvas.Canvas(str(A/'status.pdf'),pagesize=A4); W,H=A4
c.setTitle(t['report']); c.setAuthor(''); c.setSubject('합성자료 기반 운영 현황')
def rt(x,y,s,n=11,b=False,col=ink):
 c.setFillColor(col); c.setFont('KRB' if b else 'KR',n); c.drawString(x,H-y,s)
def line(y): c.setStrokeColorRGB(.75,.78,.74); c.line(42,H-y,W-42,H-y)
rt(42,43,'운영 보고',10,True,rust)
rt(42,84,t['report'],25,True)
rt(42,115,'전체 7건 중 5건을 완료했으며, 완료 건 중 2건의 결과를 확인했다.',11)
rt(42,134,'남은 2건은 담당과 기한을 아래와 같이 정리했다.',11)
line(156)
rt(42,189,'운영 현황과 결과 확인',15,True)
for x,num,label in [(42,'7건','전체'),(211,'5건','완료'),(380,'2건','완료 중 확인')]:
 rt(x,235,num,28,True); rt(x,259,label,11)
rt(42,294,'완료 5건 가운데 확인되지 않은 건은 3건이다. 미완료 건은 2건이다.',11)
line(315)
rt(42,349,'예산 집행',15,True)
rt(42,374,'금액 단위는 원자료에 제시되지 않아 아래 수치를 그대로 기재했다.',10)
rows=[('구분','금액'),('예산','2,800'),('지급','1,450'),('지출 약정','350'),('잔액','1,000')]
for i,(k,v) in enumerate(rows):
 y=404+i*29
 if i==0:
  c.setFillColor(ink);c.rect(42,H-y-8,W-84,29,fill=1,stroke=0)
 rt(54,y+5,k,11,i==0,cream if i==0 else ink);rt(438,y+5,v,11,i==0,cream if i==0 else ink)
rt(42,567,'지급 1,450과 지출 약정 350을 반영한 잔액은 1,000이다.',11)
line(589)
rt(42,623,'다음 작업',15,True)
rt(42,654,'대상',10,True);rt(173,654,'담당',10,True);rt(340,654,'기한',10,True)
line(665)
rt(42,687,'R02',11);rt(173,687,'한담당',11);rt(340,687,'미정',11)
rt(42,718,'R06',11);rt(173,718,'미정',11);rt(340,718,'미정',11)
rt(42,752,'R02의 기한과 R06의 담당·기한을 정하는 작업이 남아 있다.',11)
line(777)
rt(42,800,'합성자료 · 제공된 운영 수치를 사용했다. 집계 기준일은 제시되지 않았다.',9)
c.showPage();c.save()
subprocess.run([POP,'-scale-to','1400','-png','-singlefile',str(A/'status.pdf'),str(A/'status-preview')],check=True)
# video: four 4-second scenes, restrained seam motion
proc=subprocess.Popen([FF,'-y','-f','rawvideo','-pixel_format','rgb24','-video_size','720x1280','-framerate','12','-i','-','-an','-c:v','libx264','-preset','medium','-crf','26','-pix_fmt','yuv420p','-movflags','+faststart',str(A/'event.mp4')],stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
for f in range(192):
 s=f//48; v=Image.new('RGB',(720,1280),cream); q=ImageDraw.Draw(v)
 txt(q,(48,45),'오래 쓰는 물건 수선 교실',29,b=True)
 txt(q,(48,98),'2027.05.22  10:30',28,rust,True)
 q.line((48,157,672,157),fill=ink,width=2)
 txt(q,(48,196),f'0{s+1} / 04',22,rust)
 if s==0:
  txt(q,(45,260),'오래 쓰는 물건,',53,b=True);txt(q,(45,334),'다시 한 땀.',60,b=True)
  stitch(q,(48,464,624,324)); txt(q,(48,853),'다온생활문화센터 2층',35,b=True);txt(q,(48,918),'100분 동안 함께하는 수선 교실',28)
 elif s==1:
  txt(q,(48,260),'함께할 분을',54,b=True);txt(q,(48,336),'기다립니다.',54,b=True)
  txt(q,(48,489),'18명',110,rust,True);txt(q,(48,653),'모집 인원',30)
  txt(q,(48,786),'신청 마감  05.19',39,b=True);txt(q,(48,870),'교육 시간  100분',34)
 elif s==2:
  txt(q,(48,260),'준비물',57,b=True);txt(q,(48,399),'수선할 옷 1벌',45,b=True);txt(q,(48,475),'필기도구',45,b=True)
  stitch(q,(48,601,624,221));txt(q,(48,897),'실내 행사로 우천 시에도',29);txt(q,(48,945),'동일 진행',29)
 else:
  txt(q,(48,260),'신청 안내',57,b=True)
  txt(q,(48,414),'example.org/',43,rust,True);txt(q,(48,478),'repair-day',52,rust,True)
  txt(q,(48,655),'신청 마감  05.19',37,b=True)
  txt(q,(48,773),'2027.05.22  10:30',34,b=True);txt(q,(48,832),'다온생활문화센터 2층',32,b=True)
  txt(q,(48,924),'18명 · 100분',30)
 # progressive stitched marker gives subtle movement without disrupting text
 for j in range(int((f%48)/48*18)+1): q.line((48+j*34,1090,63+j*34,1090),fill=rust,width=4)
 txt(q,(48,1160),'합성자료 · 행사 및 신청 정보는 예시입니다.',20)
 proc.stdin.write(v.tobytes())
proc.stdin.close(); assert proc.wait()==0
for sec in (2,6,10,14): subprocess.run([FF,'-y','-ss',str(sec),'-i',str(A/'event.mp4'),'-frames:v','1',str(A/f'frame-{sec:02d}s.png')],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
subprocess.run([FF,'-v','error','-i',str(A/'event.mp4'),'-f','null','-'],check=True)
print('Rendered',[(p.name,p.stat().st_size) for p in A.iterdir()])

# Sources applied: instructions/minstar-visual-design/SKILL.md,
# instructions/minstar-visual-design/references/media.md,
# instructions/minstar-project-report/SKILL.md,
# instructions/minstar-project-report/references/writing-style.md; task.json.
# Self-review: actual PDF raster and all four MP4-extracted frames inspected.
# No revisions needed after visual inspection. GUI playback was not executed.
def luminance(h):
 rgb=[int(h[i:i+2],16)/255 for i in (1,3,5)]
 rgb=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in rgb]
 return sum(a*b for a,b in zip(rgb,(.2126,.7152,.0722)))
for fg,bg in [(ink,cream),(rust,cream),(cream,ink)]:
 x,y=sorted((luminance(fg),luminance(bg)));print(fg,bg,round((y+.05)/(x+.05),2))
