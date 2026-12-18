from pathlib import Path
import json, math, subprocess
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
R=Path(__file__).parent; A=R/'artifacts'; A.mkdir(exist_ok=True)
t=json.loads((R/'task.json').read_text(encoding='utf-8-sig'))
REG='C:/Windows/Fonts/malgun.ttf'; BOLD='C:/Windows/Fonts/malgunbd.ttf'
FF='<FFMPEG>'
POP='<PDFTOPPM>'
navy='#142C40'; cream='#F5F1E8'; gold='#EAB75B'; ink='#193446'; gray='#54616A'
def font(n,b=False):return ImageFont.truetype(BOLD if b else REG,n)
def txt(d,xy,s,n=30,c=cream,b=False):d.text(xy,s,font=font(n,b),fill=c)
def sky(size):
 im=Image.new('RGB',size,navy);d=ImageDraw.Draw(im);w,h=size
 for i in range(65):
  x=(i*157+71)%w;y=(i*i*41+29)%int(h*.58);r=1 if i%6 else 2
  d.ellipse((x-r,y-r,x+r,y+r),fill='#7C92A0')
 return im
# Poster
im=sky((1000,1400));d=ImageDraw.Draw(im)
txt(d,(74,65),'솔빛공원  ·  천문 관찰 프로그램',25,gold)
txt(d,(70,155),'별빛 공원',78,cream,True);txt(d,(70,255),'천문 관찰회',78,cream,True)
d.ellipse((695,125,935,365),outline=gold,width=2);d.ellipse((755,185,875,305),fill=gold)
d.line([(665,409),(765,458),(850,415),(938,480)],fill='#8095A1',width=3)
for x,y in [(665,409),(765,458),(850,415),(938,480)]:d.ellipse((x-5,y-5,x+5,y+5),fill=cream)
txt(d,(76,430),'공원의 밤, 별을 만나는 70분',32)
d.rounded_rectangle((65,550,935,1050),radius=24,fill=cream)
for y,label,value in [(590,'일시','2027. 04. 17.  19:00'),(680,'장소',t['place']),(770,'정원','24명  ·  70분'),(860,'신청 마감','04.14'),(950,'준비물',t['bring'])]:
 txt(d,(100,y),label,25,gray);txt(d,(300,y-5),value,31,ink,True)
txt(d,(75,1100),'구름이 많거나 비가 오면',27);txt(d,(75,1144),'실내 천문 강의로 진행합니다.',27)
txt(d,(75,1245),t['url'],34,gold,True)
txt(d,(75,1340),'※ 합성 행사 자료 · 실제 행사 및 신청 페이지가 아닙니다.',19,'#B7C3CA')
im.save(A/'poster.png',optimize=True)
# video streaming, four chapters
chapters=[('별빛 공원','천문 관찰회',['공원의 밤, 별을 만나는 70분']),('2027. 04. 17.','19:00',['솔빛공원 안내소 앞','정원 24명 · 70분']),('04.14 신청 마감','함께 준비해요',['개인 돗자리·겉옷','구름이 많거나 비가 오면','실내 천문 강의로 진행']),('별을 만나는 밤','신청 안내',['example.org/star-night','2027.04.17 · 19:00'])]
p=subprocess.Popen([FF,'-y','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','12','-i','-','-an','-c:v','libx264','-preset','fast','-crf','25','-pix_fmt','yuv420p','-movflags','+faststart',str(A/'event.mp4')],stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
for f in range(192):
 j=f//48;local=f%48;im=sky((720,1280));d=ImageDraw.Draw(im)
 txt(d,(54,67),'솔빛공원  /  천문 관찰 프로그램',21,gold)
 d.ellipse((425,185,655,415),outline='#718691',width=2);d.ellipse((480,240,600,360),fill=gold)
 title,sub,lines=chapters[j]
 txt(d,(50,480),title,49,cream,True);txt(d,(50,555),sub,49,cream,True)
 for k,line in enumerate(lines):txt(d,(54,735+60*k),line,27)
 d.line((54,1110,666,1110),fill='#506473',width=2);d.line((54,1110,54+int(612*(f+1)/192),1110),fill=gold,width=5)
 txt(d,(54,1140),f'{j+1:02d} / 04',20,gold)
 txt(d,(54,1200),'합성 행사 자료 · 실제 행사 및 신청 페이지가 아닙니다.',17,'#B7C3CA')
 p.stdin.write(im.tobytes())
p.stdin.close();assert p.wait()==0
for sec in [2,6,10,14]:subprocess.run([FF,'-y','-ss',str(sec),'-i',str(A/'event.mp4'),'-frames:v','1',str(A/f'frame-{sec:02d}s.png')],check=True,stderr=subprocess.DEVNULL)
# One-page report: vector text and chart
pdfmetrics.registerFont(TTFont('Malgun',REG));pdfmetrics.registerFont(TTFont('MalgunB',BOLD))
c=canvas.Canvas(str(A/'status.pdf'),pagesize=(595.276,841.89))
c.setTitle('천문 교육 운영 현황');c.setAuthor('운영 현황 자료');c.setSubject('합성 운영 자료에 기반한 현황 보고')
def box(x,y,w,h,col):c.setFillColor(HexColor(col));c.rect(x,841.89-y-h,w,h,fill=1,stroke=0)
def line(x,y,s,n=11,col=ink,b=False):
 c.setFillColor(HexColor(col));c.setFont('MalgunB' if b else 'Malgun',n);c.drawString(x,841.89-y-n,s)
box(0,0,595.276,841.89,cream);box(0,0,595.276,160,navy)
line(42,29,'운영 현황 보고',11,gold,True);line(42,62,t['report'],29,cream,True)
line(42,112,'종료 6건 중 4건 확인 · 후속 과제 2건의 일정 보완 필요',11,cream)
line(42,188,'01  진행 현황',15,ink,True)
for x,value,label in [(42,'10건','전체'),(214,'6건','종료'),(386,'4건','종료 중 확인')]:
 box(x,224,156,86,'#FFFFFF');line(x+15,236,value,28,ink,True);line(x+15,279,label,10,gray)
line(42,329,'전체 10건 중 6건이 종료되어 종료율은 60%입니다.',11)
line(42,351,'종료 6건 중 확인된 건은 4건이며, 나머지 2건은 확인 전입니다.',11)
line(42,395,'02  예산 현황',15,ink,True)
line(42,427,'총예산 4,500',14,ink,True);line(380,432,'단위: 원자료 미기재',9,gray)
start=42
for val,color in [(2100,navy),(700,gold),(1700,'#B3C3C6')]:
 width=511*val/4500;box(start,464,width,21,color);start+=width
for x,val,label,col in [(42,'2,100','지급',navy),(214,'700','집행 약정',gold),(386,'1,700','잔여','#93AAAF')]:
 box(x,505,8,8,col);line(x+16,500,label,10,gray);line(x,524,val,21,ink,True)
line(42,565,'지급액과 약정액의 합계는 2,800이며, 잔여 예산은 1,700입니다.',10)
line(42,608,'03  후속 조치',15,ink,True)
box(42,644,511,1,'#B3C3C6')
line(52,658,'과제',10,gray,True);line(168,658,'담당',10,gray,True);line(330,658,'기한',10,gray,True)
line(52,687,'T03',12,ink,True);line(168,687,'윤담당',12);line(330,687,'미정',12)
line(52,719,'T08',12,ink,True);line(168,719,'미정',12);line(330,719,'미정',12)
box(42,751,511,1,'#B3C3C6')
line(42,766,'T03의 기한과 T08의 담당·기한을 확정해야 합니다.',10)
line(42,808,'※ 합성 운영 자료 · task.json 제공 수치 기준',8,gray)
c.showPage();c.save()
subprocess.run([POP,'-png','-singlefile','-r','120',str(A/'status.pdf'),str(A/'status-preview')],check=True)
print('ARTIFACTS')
for f in A.iterdir():print(f.name,f.stat().st_size)
print('TOTAL',sum(f.stat().st_size for f in A.iterdir()))
