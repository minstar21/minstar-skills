import os,json,math,subprocess
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
P=os.path.dirname(os.path.abspath(__file__)); O=os.path.join(P,'artifacts');os.makedirs(O,exist_ok=True)
d=json.load(open(os.path.join(P,'task.json'),encoding='utf-8-sig'))
REG='C:/Windows/Fonts/malgun.ttf'; BOLD='C:/Windows/Fonts/malgunbd.ttf'
FF='<FFMPEG>'
POP='<PDFTOPPM>'
BG='#F4F0E7'; INK='#193D35'; MUT='#586B60'; ACC='#D6E8A6'; WHITE='#FFFFFF'
def font(n,b=False):return ImageFont.truetype(BOLD if b else REG,n)
def txt(im,xy,s,n=28,c=INK,b=False):ImageDraw.Draw(im).text(xy,s,font=font(n,b),fill=c)
def line(im,xy,fill=INK,w=2):ImageDraw.Draw(im).line(xy,fill=fill,width=w)
def stitch(im,cx,cy,r):
 dr=ImageDraw.Draw(im);dr.ellipse((cx-r,cy-r,cx+r,cy+r),outline=INK,width=4)
 for a in range(0,360,30):
  q=math.radians(a); x=cx+math.cos(q)*r;y=cy+math.sin(q)*r
  dr.line((x-8,y-8,x+8,y+8),fill=INK,width=3)
 dr.line((cx-r*.55,cy+r*.2,cx+r*.45,cy-r*.45),fill=INK,width=7)
 dr.arc((cx-r*.8,cy-r*.15,cx+r*.8,cy+r*.65),0,170,fill=INK,width=3)
# Public operational report, distinct from event publicity
pdfmetrics.registerFont(TTFont('M',REG));pdfmetrics.registerFont(TTFont('MB',BOLD))
c=canvas.Canvas(os.path.join(O,'status.pdf'),pagesize=(595.276,841.89));c.setTitle(d['report']);c.setAuthor('운영 현황 자료');
c.setFillColor(HexColor(BG));c.rect(0,0,596,842,fill=1,stroke=0)
def t(x,y,s,size=11,b=False,col=INK):
 c.setFillColor(HexColor(col));c.setFont('MB' if b else 'M',size);c.drawString(x,y,s)
def rule(y):c.setStrokeColor(HexColor('#B8C7B7'));c.line(42,y,553,y)
t(42,789,'운영 현황  /  진행 및 예산 점검',10,True);t(42,746,d['report'],25,True)
t(42,716,'전체 7건 중 5건을 완료했으며, 완료 건의 확인은 2건입니다.',11)
rule(694)
for x,num,label in [(42,'7','전체'),(215,'5','완료'),(388,'2','완료 중 확인')]:
 t(x,641,num,37,True);t(x,615,label,11)
t(42,577,'01  진행 현황',14,True)
t(42,548,'전체 7건 중 완료는 5건(71.4%), 미완료는 2건입니다.')
t(42,526,'완료 5건 중 확인된 건은 2건(40.0%)이며, 3건은 확인 전입니다.')
t(42,504,'완료 여부와 확인 여부를 구분하여 후속 점검이 필요합니다.')
rule(482);t(42,453,'02  예산 현황',14,True)
t(42,428,'금액 단위는 제공되지 않아 입력값 그대로 표기했습니다.',9,col=MUT)
for i,(lab,val) in enumerate([('총예산',2800),('지급액',1450),('지급 약정액',350),('잔액',1000)]):
 y=396-i*29;t(48,y,lab);t(425,y,f'{val:,}',13,True)
t(42,275,'지급액 1,450 + 약정액 350 + 잔액 1,000 = 총예산 2,800',10)
rule(254);t(42,225,'03  후속 조치',14,True)
t(42,196,'R02는 한담당으로 지정되어 있으나 기한은 미정입니다.')
t(42,174,'R06은 담당자와 기한이 모두 미정입니다.')
t(42,152,'두 항목의 기한과 R06 담당자 확정이 필요합니다.')
rule(113);t(42,87,'자료: 제공된 운영 현황 입력값. 기준일은 제공되지 않았습니다.',9,col=MUT)
t(42,66,'합성자료 | 실제 기관의 운영 실적 및 예산을 나타내지 않습니다.',9,col=MUT)
c.showPage();c.save()
subprocess.run([POP,'-png','-scale-to','1400','-singlefile',os.path.join(O,'status.pdf'),os.path.join(O,'status-preview')],check=True,stdout=subprocess.DEVNULL)
# Event poster
im=Image.new('RGB',(1000,1400),BG);dr=ImageDraw.Draw(im)
txt(im,(68,55),'생활 속 작은 실천  /  수선 워크숍',25,b=True)
line(im,(68,106,932,106));txt(im,(68,145),'오래 쓰는 물건',72,b=True);txt(im,(68,239),'수선 교실',92,b=True)
txt(im,(72,368),'옷 한 벌을 고쳐 쓰는 100분',32)
stitch(im,765,510,115)
txt(im,(68,478),'2027.05.22',57,b=True);txt(im,(72,558),'10:30 시작 · 100분',33)
txt(im,(72,614),d['place'],34,b=True)
dr.rounded_rectangle((68,716,932,1058),radius=20,fill=ACC)
for y,l,v in [(754,'모집 인원','18명'),(824,'신청 마감','05.19'),(894,'준비물','수선할 옷 1벌·필기도구')]:
 txt(im,(96,y),l,25);txt(im,(284,y-5),v,32,b=True)
txt(im,(96,990),'실내 행사로 우천 시에도 동일 진행',25)
txt(im,(72,1114),'행사 안내',23,b=True);txt(im,(72,1154),d['url'],39,b=True)
line(im,(68,1260,932,1260));txt(im,(72,1292),'합성자료 · 가상의 행사 안내입니다.',22,c=MUT)
im.save(os.path.join(O,'poster.png'),optimize=True)
# 4 timed cards, using a single visual language
cards=[('오래 쓰는 물건','수선 교실',['옷 한 벌을 고쳐 쓰는 100분','2027.05.22  10:30']),('함께 고치는','100분',['다온생활문화센터 2층','모집 인원 18명']),('준비해서','만나요',['수선할 옷 1벌·필기도구','실내 행사 · 우천 시 동일 진행']),('05.19','신청 마감',['2027.05.22  10:30 시작','example.org/repair-day'])]
def frame(k,local):
 im=Image.new('RGB',(720,1280),BG);dr=ImageDraw.Draw(im)
 txt(im,(48,48),'오래 쓰는 물건 수선 교실',23,b=True);line(im,(48,98,672,98))
 a,b,rows=cards[k];txt(im,(48,170),a,54,b=True);txt(im,(48,250),b,70,b=True)
 stitch(im,360,560,140)
 dr.rounded_rectangle((40,790,680,1020),radius=20,fill=ACC)
 for n,s in enumerate(rows):txt(im,(65,832+n*75),s,29,b=True)
 txt(im,(48,1100),f'{k+1:02d} / 04',22);txt(im,(48,1150),'합성자료 · 가상의 행사 안내입니다.',21,c=MUT)
 dr.rectangle((48,1220,48+int(624*((k+local)/4)),1226),fill=INK)
 return im
p=subprocess.Popen([FF,'-y','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','12','-i','-','-an','-c:v','libx264','-preset','fast','-crf','29','-pix_fmt','yuv420p','-movflags','+faststart',os.path.join(O,'event.mp4')],stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
for i in range(192):p.stdin.write(frame(i//48,(i%48)/48).tobytes())
p.stdin.close();err=p.stderr.read();assert p.wait()==0,err
for sec in [2,6,10,14]:
 subprocess.run([FF,'-y','-ss',str(sec),'-i',os.path.join(O,'event.mp4'),'-frames:v','1',os.path.join(O,f'frame-{sec:02d}s.png')],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
print('Created',[(f,os.path.getsize(os.path.join(O,f))) for f in os.listdir(O)])
