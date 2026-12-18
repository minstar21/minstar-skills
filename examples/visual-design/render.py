"""Local synthetic design walkthrough. Requires Pillow/reportlab and local fonts/FFmpeg."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen import canvas as pdfcanvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import subprocess,json,math,html,sys,os,shutil
B=Path(__file__).resolve().parent;O=B/'artifacts';O.mkdir(exist_ok=True)
FONT=Path(os.environ.get('MINSTAR_FONT','C:/Windows/Fonts/malgun.ttf'))
BOLD=Path(os.environ.get('MINSTAR_BOLD_FONT','C:/Windows/Fonts/malgunbd.ttf'))
FF=Path(os.environ.get('FFMPEG',shutil.which('ffmpeg') or 'ffmpeg'))
INK='#212529';WHITE='#ffffff';PAPER='#f8f9fa';TEAL='#087f5b';ORANGE='#e8590c'
pdfmetrics.registerFont(TTFont('Body',str(FONT)));pdfmetrics.registerFont(TTFont('Bold',str(BOLD)))
class Page:
    def __init__(self,w,h,bg,document=False):
        self.w=w;self.h=h;self.im=Image.new('RGB',(w,h),bg);self.d=ImageDraw.Draw(self.im);self.svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'];self.pdf=None
        if document:
            self.pdf=pdfcanvas.Canvas(str(O/'_pending.pdf'),pagesize=(595.28,841.89),invariant=1)
            self.pdf.scale(595.28/w,841.89/h)
        self.rect(0,0,w,h,bg)
    def rect(self,x,y,w,h,c):
        self.d.rectangle((x,y,x+w,y+h),fill=c);self.svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
        if self.pdf:self.pdf.setFillColor(c);self.pdf.rect(x,self.h-y-h,w,h,stroke=0,fill=1)
    def line(self,points,c=INK,width=2):
        self.d.line(points,fill=c,width=width);p=' '.join(f'{x},{y}' for x,y in points);self.svg.append(f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="{width}"/>')
        if self.pdf:
            self.pdf.setStrokeColor(c);self.pdf.setLineWidth(width)
            for (x,y),(u,v) in zip(points,points[1:]):self.pdf.line(x,self.h-y,u,self.h-v)
    def text(self,x,y,s,size=28,c=INK,bold=False):
        font=ImageFont.truetype(str(BOLD if bold else FONT),size)
        box=self.d.textbbox((x,y),s,font=font,anchor='lt')
        assert box[2]<=self.w-10 and box[3]<=self.h-8,(s,box,self.w,self.h)
        self.d.text((x,y),s,font=font,fill=c,anchor='lt')
        # SVG/PDF baseline derived from the actual font metrics for matching placement.
        ascent=font.getmetrics()[0];off=font.getbbox(s)[1];baseline=y+ascent-off
        self.svg.append(f'<text x="{x}" y="{baseline}" font-family="Malgun Gothic,sans-serif" font-size="{size}" font-weight="{700 if bold else 400}" fill="{c}">{html.escape(s)}</text>')
        if self.pdf:self.pdf.setFont('Bold' if bold else 'Body',size);self.pdf.setFillColor(c);self.pdf.drawString(x,self.h-baseline,s)
    def save(self,name):
        self.im.save(O/(name+'.png'))
        (O/(name+'.svg')).write_text('\n'.join(self.svg+['</svg>']),encoding='utf-8')
        if self.pdf:
            self.pdf.showPage();self.pdf.save();(O/'_pending.pdf').replace(O/(name+'.pdf'))
def doc(after):
    p=Page(1240,1754,PAPER if after else WHITE,True)
    if not after:
        p.rect(65,70,1110,150,'#edf2ff');p.text(100,111,'2월 교육 운영 보고',48,bold=True)
        for y,title,rows in [(285,'운영 현황',['교육 6건 중 운영 종료 4건 (66.7%)','결과 확인 완료 2건 / 전체 6건 (33.3%)','운영 종료 중 결과 확인 2건 / 4건 (50.0%)']),(700,'예산 현황 · 천원',['승인액 2,250 / 지출액 1,160 (51.6%)','집행 예정 계약액 330','지출·계약 예정액 차감 잔액 760']),(1115,'다음 업무',['A02 결과 확인: 이담당 / 기한 확인 필요','A06 결과 확인: 담당·기한 확인 필요'])]:
            p.rect(65,y,1110,345,'#f1f3f5');p.text(100,y+34,title,38,bold=True)
            for i,s in enumerate(rows):p.text(100,y+114+i*62,s,30)
    else:
        p.text(80,74,'2월 교육 운영 보고',28,TEAL,bold=True)
        p.text(80,155,'운영 종료와 결과 확인을',56,bold=True);p.text(80,230,'구분해 보고합니다',56,bold=True)
        p.line([(80,344),(1160,344)],TEAL,5)
        p.text(80,390,'운영 종료',30);p.text(80,445,'4 / 6',80,TEAL,True);p.text(80,575,'66.7%',36,TEAL)
        p.text(690,390,'결과 확인 완료',30);p.text(690,445,'2 / 6',80,bold=True);p.text(690,575,'33.3%',36,TEAL)
        p.text(80,680,'종료한 4건 중 결과 확인은 2건입니다 (50.0%).',34,bold=True)
        p.text(80,744,'A02·A06의 결과 확인을 다음 업무로 남깁니다.',30)
        p.line([(80,839),(1160,839)],'#adb5bd',2)
        p.text(80,893,'예산 · 천원',32,bold=True)
        for x,n,v in [(80,'승인액','2,250'),(470,'지출액','1,160'),(860,'계약 예정액','330')]:p.text(x,956,n,27);p.text(x,1007,v,53,bold=True)
        p.text(80,1115,'지출·계약 예정액 차감 잔액',28);p.text(950,1092,'760',53,bold=True);p.text(80,1170,'지출률 51.6%',27)
        p.rect(80,1240,1080,300,'#e6fcf5');p.text(110,1267,'다음 업무',33,TEAL,True)
        for x,label in [(110,'대상'),(550,'담당'),(820,'기한')]:p.text(x,1332,label,24,TEAL,True)
        for y,task,owner in [(1388,'A02 결과 확인','이담당'),(1460,'A06 결과 확인','확인 필요')]:
            p.text(110,y,task,28);p.text(550,y,owner,28);p.text(820,y,'확인 필요',28)
    p.text(80,1610,'근거: 합성 교육 원장 6건. 실제 기관 실적이 아닙니다.',25)
    p.text(80,1660,'합성 예제 · 같은 내용과 수치를 유지한 레이아웃 비교',23)
    p.save('document-Y' if after else 'document-X')
def skyline(p,x,y,scale=1):
    heights=[130,220,170,280,190,240]
    for i,h in enumerate(heights):
        a=x+i*105*scale;p.rect(a,y-h*scale,82*scale,h*scale,'#343a40')
        for k in range(3):p.rect(a+17*scale,y-h*scale+25*scale+k*44*scale,12*scale,17*scale,'#ffe066')

def poster(after):
    p=Page(1000,1400,'#212529' if after else WHITE)
    if not after:
        p.rect(55,60,890,260,'#edf2ff');p.text(90,105,'도시의 밤, 기록을 걷다',48,bold=True);p.text(90,202,'도시기록 밤산책 · 참여자 모집',32)
        rows=['2027.02.20 · 18:30','온빛도서관 앞 집결','90분 · 정원 24명','신청 마감 02.17','준비물: 휴대전화·편한 신발','우천 시 실내 기록 워크숍']
        for i,s in enumerate(rows):p.rect(55,370+i*115,890,90,'#f1f3f5');p.text(87,395+i*115,s,32)
        p.text(70,1130,'신청: example.org/night-walk',33,bold=True)
        p.text(70,1280,'합성 행사 · 실제 모집이 아닙니다',24)
    else:
        p.text(70,65,'도시기록 밤산책',29,'#ffc078',True)
        p.text(70,141,'도시의 밤,',82,WHITE,True);p.text(70,247,'기록을 걷다',82,WHITE,True)
        p.text(70,387,'참여자 모집',31,'#ffc078',True);skyline(p,100,705,.9)
        p.text(70,800,'02.20',91,WHITE,True);p.text(490,821,'2027 · 18:30',38,WHITE)
        p.text(70,933,'온빛도서관 앞 집결',38,WHITE);p.text(70,1001,'90분 · 정원 24명',34,WHITE);p.text(70,1065,'신청 마감 02.17',36,'#ffc078',True)
        p.text(70,1133,'준비물: 휴대전화·편한 신발',33,WHITE);p.text(70,1190,'우천 시 실내 기록 워크숍',33,WHITE)
        p.rect(70,1250,860,70,'#ffc078');p.text(92,1268,'신청: example.org/night-walk',35,bold=True)
        p.text(70,1345,'합성 행사 · 실제 모집이 아닙니다',24,WHITE)
    p.save('image-Y' if after else 'image-X')
def video_frame(after,t):
    p=Page(720,1280,INK if after else WHITE);stage=min(3,int(t/4));progress=(t%4)/4
    if not after:
        p.rect(40,60,640,170,'#edf2ff');p.text(65,97,'도시의 밤,',42,bold=True);p.text(65,160,'기록을 걷다',42,bold=True)
        scene=[['2027.02.20 · 18:30','온빛도서관 앞 집결'],['90분 · 정원 24명','도시기록 밤산책'],['휴대전화·편한 신발','우천 시 실내 기록 워크숍'],['신청 마감 02.17','example.org/night-walk']][stage]
        for i,s in enumerate(scene):p.rect(40,390+i*195,640,140,'#f1f3f5');p.text(62,440+i*195,s,32)
        p.text(52,1030,f'{stage+1} / 4',30);p.text(52,1180,'합성 행사 · 실제 모집 아님',22)
    else:
        p.text(48,62,'도시의 밤, 기록을 걷다',28,'#ffc078',True)
        if stage==0:
            p.text(48,180,'도시의 밤,',64,WHITE,True);p.text(48,270,'기록을 걷다',64,WHITE,True);skyline(p,60,775,.88);p.text(48,1030,'2027.02.20 · 18:30',34,WHITE)
        elif stage==1:
            p.text(48,182,'2027',38,WHITE);p.text(48,282,'02.20',112,'#ffc078',True);p.text(48,455,'18:30',72,WHITE,True);p.text(48,620,'온빛도서관 앞 집결',38,WHITE);p.text(48,740,'90분 · 정원 24명',38,WHITE)
        elif stage==2:
            p.text(48,195,'가볍게 준비하세요',47,WHITE,True)
            p.text(48,395,'휴대전화·편한 신발',40,'#ffc078',True)
            p.line([(48,535),(670,535)],'#adb5bd',2);p.text(48,650,'우천 시',34,WHITE);p.text(48,716,'실내 기록 워크숍',40,WHITE,True)
        else:
            p.text(48,240,'신청 마감',42,WHITE);p.text(48,340,'02.17',116,'#ffc078',True)
            p.rect(48,625,624,140,'#ffc078');p.text(67,675,'example.org/night-walk',33,bold=True)
            p.text(48,870,'2027.02.20 · 18:30',34,WHITE);p.text(48,955,'온빛도서관 앞 집결',33,WHITE)
        p.rect(48,1110,int(624*(stage+progress)/4),5,'#ffc078');p.text(48,1180,'합성 행사 · 실제 모집 아님',22,WHITE)
    return p.im
def video(after):
    name='video-Y' if after else 'video-X';fps=12
    command=[str(FF),'-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r',str(fps),'-i','-','-an','-c:v','libx264','-preset','fast','-crf','27','-pix_fmt','yuv420p','-movflags','+faststart',str(O/(name+'.mp4'))]
    process=subprocess.Popen(command,stdin=subprocess.PIPE,stderr=subprocess.PIPE)
    try:
        for n in range(16*fps):process.stdin.write(video_frame(after,n/fps).tobytes())
    finally:process.stdin.close()
    error=process.stderr.read();assert process.wait()==0,error.decode(errors='replace')
    for t in [2,6,10,14]:
        result=subprocess.run([str(FF),'-y','-loglevel','error','-ss',str(t),'-i',str(O/(name+'.mp4')),'-frames:v','1',str(O/f'{name}-{t:02}.png')],capture_output=True);assert result.returncode==0
    result=subprocess.run([str(FF),'-v','error','-i',str(O/(name+'.mp4')),'-f','null','-'],capture_output=True);assert result.returncode==0,result.stderr
def compare(a,b,out,size):
    left=Image.open(O/a);right=Image.open(O/b);left.thumbnail(size);right.thumbnail(size)
    result=Image.new('RGB',(size[0]*2+36,size[1]+70),WHITE);d=ImageDraw.Draw(result);font=ImageFont.truetype(str(BOLD),26)
    d.text((18,15),'X',font=font,fill=INK);d.text((size[0]+36,15),'Y',font=font,fill=INK)
    result.paste(left,(0,65));result.paste(right,(size[0]+36,65));result.save(O/out)
if __name__=='__main__':
    for after in [False,True]:doc(after);poster(after);video(after)
    compare('document-X.png','document-Y.png','document-comparison.png',(620,877));compare('image-X.png','image-Y.png','image-comparison.png',(500,700))
    sheet=Image.new('RGB',(1200,1150),WHITE);d=ImageDraw.Draw(sheet);font=ImageFont.truetype(str(BOLD),23)
    for row,label in enumerate(['X','Y']):
        for col,t in enumerate([2,6,10,14]):
            im=Image.open(O/f'video-{label}-{t:02}.png');im.thumbnail((280,500));sheet.paste(im,(col*300,row*570+42));d.text((col*300+10,row*570+7),f'{label} / {t}s',font=font,fill=INK)
    sheet.save(O/'video-contact.png')
    (B/'brief.json').write_text(json.dumps({'document':{'title':'2월 교육 운영 보고','records':6,'operation_finished':4,'result_confirmed':2,'confirmed_among_finished':'2/4','budget_thousand':2250,'paid_thousand':1160,'committed_thousand':330,'remaining_after_both':760,'next':'A02 이담당 기한 확인 필요 / A06 담당·기한 확인 필요'},'event':{'title':'도시의 밤, 기록을 걷다','date':'2027.02.20','time':'18:30','meeting':'온빛도서관 앞','minutes':90,'capacity':24,'deadline':'02.17','bring':'휴대전화·편한 신발','rain':'실내 기록 워크숍','url':'example.org/night-walk'},'conditions':'Synthetic examples. X and Y contain same essential facts. Videos 720x1280 12fps 16s silent. X is an authored neutral baseline, not a measured no-skill model run. Y is author-produced applying visual-design. Review actual artifacts; do not infer causal/model improvement. No image generation model used.'},ensure_ascii=False,indent=2),encoding='utf-8')
    print('Document PDFs/SVGs, poster PNGs/SVGs, 16-second MP4s and comparisons rendered locally.')
