from pathlib import Path
import math, subprocess, json
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'artifacts'; OUT.mkdir(exist_ok=True)
FF='<FFMPEG>'
POP='<PDFTOPPM>'
REG='C:/Windows/Fonts/malgun.ttf'; BOLD='C:/Windows/Fonts/malgunbd.ttf'
CREAM='#F5EEDC'; INK='#193C2B'; ORANGE='#963F20'; LIGHT='#D9E2C7'
def font(n,b=False): return ImageFont.truetype(BOLD if b else REG,n)
def txt(d,xy,s,n=30,fill=INK,b=False): d.text(xy,s,font=font(n,b),fill=fill)
def sprout(d,x,y,s=1):
    d.line((x,y,x,y-130*s),fill=INK,width=max(2,int(9*s)))
    d.ellipse((x-115*s,y-165*s,x,y-90*s), fill=INK)
    d.ellipse((x,y-210*s,x+115*s,y-135*s), fill=ORANGE)
def poster():
    im=Image.new('RGB',(1000,1400),CREAM); d=ImageDraw.Draw(im)
    txt(d,(66,48),'느티마을  /  함께 나누는 봄',26,b=True)
    d.line((66,99,934,99),fill=INK,width=2)
    txt(d,(62,126),'동네 씨앗도서관',60,b=True)
    txt(d,(58,201),'봄 교환회',112,b=True)
    # A seed envelope gives the theme a concrete central form.
    d.polygon([(95,419),(455,340),(559,722),(199,801)],fill=LIGHT)
    d.line([(95,419),(311,509),(455,340)],fill=INK,width=3)
    sprout(d,339,706,1.05)
    txt(d,(593,411),'씨앗 한 봉투,',36,b=True)
    txt(d,(593,466),'새로운 이웃.',36,b=True)
    txt(d,(593,563),'2027.03.13',39,b=True)
    txt(d,(593,621),'14:00',63,b=True)
    txt(d,(593,704),'80분 · 30명',30)
    d.line((66,849,934,849),fill=INK,width=2)
    txt(d,(66,875),'장소',24,b=True); txt(d,(254,866),'느티마을회관 앞',38,b=True)
    txt(d,(66,950),'신청 마감',24,b=True); txt(d,(254,941),'03.10',38,b=True)
    txt(d,(66,1025),'준비물',24,b=True)
    txt(d,(254,1020),'이름표 붙인 씨앗 봉투와 필기도구',30)
    txt(d,(66,1102),'우천 안내',24,b=True)
    txt(d,(254,1097),'비오면 회관 실내 교환회',30)
    d.rectangle((66,1196,934,1288), fill=INK)
    txt(d,(94,1214),'신청  example.org/seed-day',36,CREAM,True)
    txt(d,(66,1322),'합성 행사 · 실제 개최·모집 정보가 아닙니다.',24)
    im.save(OUT/'poster.png')

def pdf():
    pdfmetrics.registerFont(TTFont('Malgun',REG));pdfmetrics.registerFont(TTFont('MalgunB',BOLD))
    c=canvas.Canvas(str(OUT/'status.pdf'),pagesize=(595.276,841.89))
    c.setTitle('씨앗도서관 운영 현황')
    def text(x,y,s,size=11,b=False,color=INK):
        c.setFillColor(HexColor(color));c.setFont('MalgunB' if b else 'Malgun',size);c.drawString(x,841.89-y,s)
    def line(y):
        c.setStrokeColor(HexColor(INK));c.setLineWidth(.6);c.line(42,841.89-y,553,841.89-y)
    c.setFillColor(HexColor(CREAM));c.rect(0,0,595.276,841.89,fill=1,stroke=0)
    text(42,45,'월간 운영 보고',10,True)
    text(42,92,'씨앗도서관 운영 현황',26,True)
    text(42,121,'운영 8회 중 5회가 종료됐으며, 종료한 5회 중 3회의 결과를 확인했다.',10.5)
    line(146)
    text(42,177,'운영 실적',15,True)
    # Equal type sizes, with explicit denominator relationships.
    for x,label,value in [(42,'월간 운영','8회'),(223,'운영 종료','5회'),(404,'결과 확인','3회')]:
        text(x,207,label,10,True);text(x,248,value,30,True)
    text(42,279,'운영 종료: 월간 운영 8회 중 5회  /  결과 확인: 종료 5회 중 3회',10)
    line(302)
    text(42,336,'예산 집행',15,True);text(475,335,'단위: 천원',9)
    rows=[('예산','3,200'),('지출','1,780'),('계약 예정','420'),('둘 차감 잔액','1,000')]
    for i,(label,val) in enumerate(rows):
        y=368+i*34
        if i==3:
            c.setFillColor(HexColor(LIGHT));c.rect(42,841.89-y-10,511,30,fill=1,stroke=0)
        text(53,y,label,11,i==3);text(480,y,val,11,i==3)
    text(42,512,'잔액은 예산에서 지출과 계약 예정 금액을 모두 차감해 계산했다.',10)
    text(42,532,'3,200 - 1,780 - 420 = 1,000천원',10,True)
    line(555)
    text(42,589,'다음 업무',15,True)
    for x,s in [(53,'업무'),(225,'담당'),(414,'기한')]:text(x,619,s,10,True)
    line(630)
    for y,items in [(657,['S02','최담당','미정']),(691,['S07','미정','미정'])]:
        for x,s in zip([53,225,414],items):text(x,y,s,11)
    text(42,734,'S02의 기한과 S07의 담당·기한은 정해지지 않았다.',10)
    line(768)
    text(42,794,'합성 운영자료  |  집계 연월·기준일은 원자료에 제시되지 않았다.',9)
    c.save()
    subprocess.run([POP,'-png','-r','120','-singlefile',str(OUT/'status.pdf'),str(OUT/'status-preview')],check=True)

def scene(t):
    im=Image.new('RGB',(720,1280),CREAM);d=ImageDraw.Draw(im)
    txt(d,(48,42),'동네 씨앗도서관',27,b=True)
    d.line((48,94,672,94),fill=INK,width=2)
    txt(d,(48,119),'봄 교환회',70,b=True)
    txt(d,(48,218),'2027.03.13  14:00',36,b=True)
    # A progressive underline provides one restrained motion cue.
    d.line((48,283,48+int(624*min(t/1.5,1)),283),fill=ORANGE,width=6)
    if t<4:
        sprout(d,361,644,1.15)
        txt(d,(75,737),'씨앗 한 봉투, 새로운 이웃.',38,b=True)
        txt(d,(94,818),'느티마을회관 앞',40,b=True)
        txt(d,(219,888),'80분 · 30명',34)
    elif t<8:
        txt(d,(48,388),'어디서 만나나요?',43,b=True)
        txt(d,(48,509),'느티마을회관 앞',47,b=True)
        txt(d,(48,604),'함께 나누는 80분',35)
        txt(d,(48,671),'참여 인원 30명',35)
        d.rectangle((48,792,672,944),fill=LIGHT)
        txt(d,(73,819),'비오면',30,b=True)
        txt(d,(73,873),'회관 실내 교환회',35,b=True)
    elif t<12:
        txt(d,(48,382),'챙겨 오세요',48,b=True)
        d.polygon([(71,541),(290,504),(323,723),(104,760)],fill=LIGHT)
        d.line([(71,541),(197,604),(290,504)],fill=INK,width=3)
        txt(d,(48,821),'이름표 붙인 씨앗 봉투',38,b=True)
        txt(d,(48,893),'필기도구',38,b=True)
    else:
        txt(d,(48,358),'신청 마감 03.10',49,b=True)
        txt(d,(48,473),'느티마을회관 앞',39,b=True)
        txt(d,(48,546),'80분 · 30명',34)
        d.rectangle((48,676,672,825),fill=INK)
        txt(d,(73,700),'신청 안내',27,CREAM,True)
        txt(d,(73,754),'example.org/seed-day',33,CREAM,True)
        txt(d,(48,911),'비오면 회관 실내 교환회',30)
    d.line((48,1118,672,1118),fill=INK,width=2)
    txt(d,(48,1144),'합성 행사',24,b=True)
    txt(d,(48,1185),'실제 개최·모집 정보가 아닙니다.',24)
    return im

def video():
    args=[FF,'-y','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','24','-i','-','-an','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(OUT/'event.mp4')]
    p=subprocess.Popen(args,stdin=subprocess.PIPE,stderr=subprocess.PIPE)
    for i in range(384):p.stdin.write(scene(i/24).tobytes())
    p.stdin.close();err=p.stderr.read();p.wait()
    if p.returncode:raise RuntimeError(err.decode(errors='replace'))
    for sec in (2,6,10,14):
        subprocess.run([FF,'-y','-ss',str(sec),'-i',str(OUT/'event.mp4'),'-frames:v','1',str(OUT/f'frame-{sec:02d}s.png')],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    subprocess.run([FF,'-v','error','-i',str(OUT/'event.mp4'),'-f','null','-'],check=True)

def contrast(a,b):
    def lum(h):
        v=[int(h[i:i+2],16)/255 for i in (1,3,5)]
        v=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v]
        return sum(x*y for x,y in zip(v,[.2126,.7152,.0722]))
    x,y=sorted([lum(a),lum(b)]);return (y+.05)/(x+.05)
if __name__=='__main__':
    poster();pdf();video()
    print(json.dumps({'contrast_ink_cream':contrast(INK,CREAM),'contrast_ink_light':contrast(INK,LIGHT),'contrast_orange_cream':contrast(ORANGE,CREAM),'frames':384,'fps':24,'duration':16},indent=2))
