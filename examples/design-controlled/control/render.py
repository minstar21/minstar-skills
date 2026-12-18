from pathlib import Path
import math, subprocess
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'artifacts'; OUT.mkdir(exist_ok=True)
REG='C:/Windows/Fonts/malgun.ttf'; BOLD='C:/Windows/Fonts/malgunbd.ttf'
FF='<FFMPEG>'
POP='<PDFTOPPM>'
CREAM='#F4F0DF'; GREEN='#163F32'; LIGHT='#D9E3C3'; ORANGE='#D7673E'
def font(n,b=False): return ImageFont.truetype(BOLD if b else REG,n)
def txt(d,xy,s,n=32,fill=GREEN,b=False): d.text(xy,s,font=font(n,b),fill=fill)
def sprout(d,x,y,scale=1):
    d.line((x,y,x,y-100*scale),fill=GREEN,width=max(2,int(7*scale)))
    d.ellipse((x-75*scale,y-140*scale,x,y-80*scale),fill=GREEN)
    d.ellipse((x,y-170*scale,x+75*scale,y-100*scale),fill=ORANGE)
def poster():
    im=Image.new('RGB',(1000,1400),CREAM); d=ImageDraw.Draw(im)
    txt(d,(64,47),'NEIGHBORHOOD SEED LIBRARY',22,b=True)
    d.line((64,95,936,95),fill=GREEN,width=2)
    txt(d,(64,132),'동네 씨앗도서관',42,b=True)
    txt(d,(56,205),'봄 교환회',112,b=True)
    txt(d,(65,355),'한 봉투의 씨앗으로\n이웃의 봄을 나눠요.',34)
    d.ellipse((570,345,935,710),fill=LIGHT); sprout(d,750,652,1.6)
    d.rounded_rectangle((64,755,936,941),radius=24,fill=GREEN)
    txt(d,(94,777),'2027.03.13  토요일',45,CREAM,True)
    txt(d,(94,846),'14:00 · 느티마을회관 앞',36,CREAM,True)
    txt(d,(64,978),'80분 함께해요  /  30명 모집',30,b=True)
    txt(d,(64,1039),'신청마감  03.10',34,ORANGE,True)
    txt(d,(64,1107),'준비물  이름표 붙인 씨앗 봉투와 필기도구',27)
    txt(d,(64,1158),'비가 오면 회관 실내에서 교환회를 열어요.',27)
    d.line((64,1230,936,1230),fill=GREEN,width=2)
    txt(d,(64,1253),'신청 · example.org/seed-day',30,b=True)
    txt(d,(64,1323),'합성 행사 · 제작 실험용 가상 안내입니다.',23)
    im.save(OUT/'poster.png')
def report():
    pdfmetrics.registerFont(TTFont('Malgun',REG));pdfmetrics.registerFont(TTFont('MalgunB',BOLD))
    c=canvas.Canvas(str(OUT/'status.pdf'),pagesize=(595.276,841.89))
    def t(x,y,s,size=11,b=False,color=GREEN):
        c.setFillColor(HexColor(color));c.setFont('MalgunB' if b else 'Malgun',size);c.drawString(x,y,s)
    c.setFillColor(HexColor(CREAM));c.rect(0,0,596,842,fill=1,stroke=0)
    t(44,795,'운영 보고  /  합성 자료',10,True)
    t(42,745,'씨앗도서관 운영 현황',28,True)
    t(44,710,'월간 운영 실적과 예산 집행, 다음 업무를 정리했습니다.',11)
    c.setStrokeColor(HexColor(GREEN));c.line(44,685,551,685)
    t(44,652,'01  운영 실적',16,True)
    for x,n,label in [(44,'8회','월간 운영'),(216,'5회','운영 종료'),(388,'3회','결과 확인')]:
        c.setFillColor(HexColor(LIGHT));c.roundRect(x,544,157,83,8,fill=1,stroke=0)
        t(x+16,589,n,25,True);t(x+16,560,label,10)
    t(44,518,'월간 운영은 8회이며, 이 중 5회가 종료되었습니다.')
    t(44,497,'결과 확인 3회는 모두 종료된 5회에 포함됩니다.')
    t(44,449,'02  예산 집행',16,True)
    t(490,449,'단위: 천원',9)
    rows=[('총예산','3,200'),('지출','1,780'),('계약 예정','420'),('지출·계약 예정 차감 잔액','1,000')]
    for i,(a,b) in enumerate(rows):
        y=416-i*29;t(44,y,a,11,i==3);t(479,y,b,12,True)
        c.setStrokeColor(HexColor('#CCD2BF'));c.line(44,y-10,551,y-10)
    t(44,283,'잔액은 총예산에서 지출과 계약 예정액을 모두 차감한 금액입니다.',10)
    t(44,237,'03  다음 업무',16,True)
    t(44,205,'업무',10,True);t(215,205,'담당',10,True);t(390,205,'기한',10,True)
    t(44,173,'S02');t(215,173,'최담당');t(390,173,'미정')
    t(44,144,'S07');t(215,144,'미정');t(390,144,'미정')
    c.line(44,113,551,113)
    t(44,87,'합성 운영 자료 · 제작 실험용 문서입니다.',9)
    t(540,45,'1',9);c.showPage();c.save()
    subprocess.run([POP,'-png','-scale-to','1600','-singlefile',str(OUT/'status.pdf'),str(OUT/'status-preview')],check=True)
def video_frame(t):
    im=Image.new('RGB',(720,1280),CREAM);d=ImageDraw.Draw(im)
    txt(d,(48,42),'동네 씨앗도서관',25,b=True)
    d.line((48,94,672,94),fill=GREEN,width=2)
    # Four readable scenes, with shared identity and a moving progress line.
    if t<4:
        txt(d,(43,163),'봄\n교환회',107,b=True)
        d.ellipse((220,510,665,955),fill=LIGHT);sprout(d,440,858,1.8)
        txt(d,(48,1000),'씨앗 한 봉투,\n이웃과 나누는 봄.',35,b=True)
    elif t<8:
        txt(d,(48,177),'우리 만나는 날',45,b=True)
        txt(d,(44,298),'2027.\n03.13',94,b=True)
        txt(d,(48,568),'토요일 오후 2시',38,ORANGE,True)
        txt(d,(48,671),'느티마을회관 앞',39,b=True)
        txt(d,(48,761),'80분 · 30명',36)
        txt(d,(48,930),'비가 오면\n회관 실내 교환회',34)
    elif t<12:
        txt(d,(48,177),'이렇게 준비해요',45,b=True)
        d.rounded_rectangle((48,301,672,641),radius=22,fill=LIGHT)
        txt(d,(78,342),'01',26,ORANGE,True)
        txt(d,(78,399),'이름표 붙인\n씨앗 봉투',47,b=True)
        txt(d,(78,545),'02  필기도구',34,b=True)
        txt(d,(48,755),'서로의 씨앗을 만나고\n새로운 봄을 심어요.',33)
        sprout(d,568,1040,.8)
    else:
        txt(d,(48,177),'봄을 나눌 이웃을\n기다립니다.',49,b=True)
        txt(d,(48,401),'신청마감',31)
        txt(d,(43,451),'03.10',105,ORANGE,True)
        txt(d,(48,651),'30명 · 80분 함께해요',31,b=True)
        d.rounded_rectangle((48,775,672,916),radius=20,fill=GREEN)
        txt(d,(76,794),'신청 안내',24,CREAM)
        txt(d,(76,842),'example.org/seed-day',28,CREAM,True)
    txt(d,(48,1170),'합성 행사 · 제작 실험용 가상 안내',21)
    d.rectangle((48,1230,48+int(624*min(t/16,1)),1236),fill=ORANGE)
    return im
def video():
    cmd=[FF,'-y','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','16','-i','-','-an','-c:v','libx264','-preset','fast','-crf','21','-pix_fmt','yuv420p','-movflags','+faststart',str(OUT/'event.mp4')]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
    for i in range(256):p.stdin.write(video_frame(i/16).tobytes())
    p.stdin.close();err=p.stderr.read();ret=p.wait()
    if ret:raise RuntimeError(err.decode(errors='replace'))
    for sec in [2,6,10,14]:
        subprocess.run([FF,'-y','-ss',str(sec),'-i',str(OUT/'event.mp4'),'-frames:v','1',str(OUT/f'frame-{sec:02d}s.png')],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
if __name__=='__main__':
    poster();report();video();print('Rendered all artifacts.')
