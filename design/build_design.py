from pathlib import Path
import math, json, os, re, sys, random, html, subprocess, concurrent.futures
D=Path(__file__).resolve().parent
EXP=D/'export'
W,H=1440,900
S=['Register','Home','Create','Editor','Library','TemplateGallery','ProjectHistory','Export','Preferences']
N=['Регистрация','Проекты','Новый холст','Редактор','Ассеты','Шаблоны','История','Экспорт','Настройки']
BLUE='#b9cdfa'
NAV=[(2,'grid'),(3,'plus'),(4,'edit'),(5,'shapes'),(6,'layers'),(7,'clock'),(8,'upload')]
LIGHT=dict(bg='#f2efe9',panel='#fbf9f4',ink='#242322',sub='#55524d',dim='#68635a',soft='#e9e4dc',border='#d5cec2',active='#f7e4dc',accent='#ba462b',button='#a63320',onbtn='#ffffff',switch='#e7e1d7',neutral='#dbd3c6',rail='#ede8e0',orange='#d65636')
DARK=dict(bg='#191a19',panel='#232421',ink='#f2ede1',sub='#c3bbab',dim='#a49d90',soft='#30312c',border='#45453e',active='#49312a',accent='#ff906c',button='#f58563',onbtn='#251710',switch='#393a34',neutral='#3c3b35',rail='#1e1f1d',orange='#ff875f')
MONO=dict(bg='#f6f7f7',panel='#ffffff',ink='#272c31',sub='#44484d',dim='#61686e',soft='#e2e4e6',border='#c8cbd0',active='#edeef0',accent='#474b52',button='#4f535b',onbtn='#ffffff',switch='#eeeeef',neutral='#cdced0',rail='#ededef',orange='#444951')
IC={'grid':'M3 3h7v7H3z M14 3h7v7h-7z M3 14h7v7H3z M14 14h7v7h-7z','plus':'M12 5v14M5 12h14','edit':'M3 21l4-.7L20.3 7l-4.1-4.1L3.8 16.3 3 21zM13.5 5.5l4.8 4.8','shapes':'M4 3h6v6H4z M14 3h6v6h-6z M3 20l5-9 5 9z M17.5 19a3.5 3.5 0 1 1 0-7 3.5 3.5 0 0 1 0 7z','layers':'M3 8l9-5 9 5-9 5-9-5z M3 12l9 5 9-5M3 16l9 5 9-5','clock':'M20 12a8 8 0 1 1-16 0 8 8 0 1 1 16 0zM12 7v5l3 2','upload':'M12 16V4M7 9l5-5 5 5M4 16v4h16v-4','settings':'M12 8a4 4 0 1 0 0 8 4 4 0 1 0 0-8zM10 3h4l.5 2.4 2 .8 2.1-1.3 2.8 2.8-1.2 2.1.8 2 2 .4v4l-2 .4-.8 2 1.2 2.1-2.8 2.8-2.1-1.3-2 .8-.5 2.1h-4l-.5-2.3-2-.7-2.1 1.3L2 20.5l1.2-2.1-.8-2-2.1-.4v-4l2.2-.4.8-2L2 7.5l2.8-2.8L7 6l2-.7z','moon':'M21 13A9 9 0 1 1 11 3a7 7 0 0 0 10 10z','sun':'M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM12 2v3m0 14v3M2 12h3m14 0h3M5 5l2 2m10 10 2 2M5 19l2-2M17 7l2-2','arrow':'M5 12h14m-6-6 6 6-6 6','back':'M19 12H5m6-6-6 6 6 6','check':'M4 12l5 5 11-11','down':'m6 9 6 6 6-6','search':'M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0zM15 15l6 6','file':'M6 3h8l4 4v14H6zM14 3v5h4M9 12h6m-6 4h6','text':'M4 5h16M12 5v15M8 20h8','eye':'M2 12s4-7 10-7 10 7 10 7-4 7-10 7-10-7-10-7zM12 9a3 3 0 1 0 0 6 3 3 0 1 0 0-6z','info':'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0zM12 11v6m0-10v1','crop':'M6 2v16h16M2 6h16v16','fit':'M3 8V3h5m8 0h5v5M3 16v5h5m8 0h5v-5','undo':'M4 8h10a7 7 0 0 1 0 14M4 8l5-5M4 8l5 5','lock':'M5 11h14v9H5zM8 11V8a4 4 0 1 1 8 0v3','close':'M5 5l14 14m0-14L5 19','sliders':'M3 7h18M3 17h18M7 4v6m10 4v6','square':'M4 4h16v16H4z','heart':'M12 20l-8-8C0 7 6 2 12 8c6-6 12-1 8 4z'}
# Use actual text nodes. DejaVu Sans covers Cyrillic offline and is widely available.
FONT='DejaVu Sans'
MONOF='DejaVu Sans Mono'
class Canvas:
 def __init__(self,p,name,w=W,h=H,mono=False):
  self.p=p;self.name=name;self.w=w;self.h=h;self.mono=mono;self.a=[]
 def add(self,s): self.a.append(str(s))
 def group(self,n,at=''):self.add(f'<g id="{n}" {at}>')
 def end(self):self.add('</g>')
 def rect(self,x,y,w,h,fill=None,r=0,st=None,sw=1,opacity=None):
  a=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill or "none"}"'
  if st:a+=f' stroke="{st}" stroke-width="{sw}"'
  if opacity is not None:a+=f' opacity="{opacity}"'
  self.add(a+'/>')
 def path(self,d,fill='none',st=None,sw=1,opacity=None):
  a=f'<path d="{d}" fill="{fill}"'
  if st:a+=f' stroke="{st}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"'
  if opacity is not None:a+=f' opacity="{opacity}"'
  self.add(a+'/>')
 def line(self,x,y,a,b,st=None,sw=1,opacity=None):
  self.path(f'M{x} {y}L{a} {b}',st=st or self.p['border'],sw=sw,opacity=opacity)
 def circle(self,x,y,r,f,st=None,sw=1,opacity=None):
  a=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f or "none"}"'
  if st:a+=f' stroke="{st}" stroke-width="{sw}"'
  if opacity is not None:a+=f' opacity="{opacity}"'
  self.add(a+'/>')
 def text(self,x,y,t,n=14,col=None,b=400,anchor='start',font=FONT,ls=0):
  self.add(f'<text x="{x}" y="{y}" font-family="{font}" font-size="{n}" font-weight="{b}" text-anchor="{anchor}" letter-spacing="{ls}" fill="{col or self.p["ink"]}">{html.escape(str(t))}</text>')
 def icon(self,n,x,y,z=18,col=None,sw=1.65):
  self.add(f'<g transform="translate({x} {y}) scale({z/24:.4f})">')
  self.path(IC.get(n,IC['square']),st=col or self.p['sub'],sw=sw)
  self.end()
 def panel(self,x,y,w,h,fill=None,r=11):
  self.rect(x,y,w,h,fill or self.p['panel'],r,self.p['border'])
 def tag(self,x,y,t,fill=None,col=None):
  w=int(18+len(t)*7);self.rect(x,y,w,23,fill or self.p['soft'],4)
  self.text(x+9,y+15,t,10,col or self.p['sub'],600,font=MONOF)
  return w
 def button(self,x,y,w,h,t,primary=False,icon=None):
  fg=self.p['onbtn'] if primary else self.p['ink']
  self.rect(x,y,w,h,self.p['button'] if primary else self.p['panel'],8,None if primary else self.p['border'])
  if icon:self.icon(icon,x+14,y+(h-16)/2,16,fg)
  if icon:self.text(x+38,y+h/2+5,t,13,fg,700)
  else:self.text(x+w/2,y+h/2+5,t,13,fg,700,'middle')
 def input(self,x,y,w,label,value=None,err=False,suffix=None):
  self.text(x,y,label,12,self.p['sub'],600)
  self.rect(x,y+11,w,44,self.p['panel'],8,self.p['accent'] if err else self.p['border'])
  if value:self.text(x+13,y+38,value,14,self.p['ink'])
  if suffix:self.text(x+w-13,y+38,suffix,12,self.p['dim'],400,'end',MONOF)
 def switches(self,x,y,on=True):
  self.rect(x,y,39,22,self.p['button'] if on else self.p['switch'],11)
  self.circle(x+28 if on else x+11,y+11,8,self.p['onbtn'] if on else self.p['ink'])
 def label(self,x,y,t,col=None):
  self.text(x,y,t,11,col or self.p['dim'],700,font=MONOF,ls=1.05)
 def save(self,p):
  p.parent.mkdir(parents=True,exist_ok=True)
  markup=f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" role="img"><title>{html.escape(self.name)}</title><desc>Оригинальный векторный дизайн «Кромка». Текст и фигуры редактируемы.</desc>'+''.join(self.a)+'</svg>\n'
  p.write_text(markup,encoding='utf-8')
def brand(c,x,y,scale=1,white=False):
 c.add(f'<g transform="translate({x} {y}) scale({scale})">')
 c.rect(0,0,35,35,c.p['button'],7)
 c.path('M11 8v19M23 8L12 19m6-5 7 13',st=c.p['onbtn'],sw=2.8)
 c.text(45,24,'КРОМКА',17,'#f8f2e8' if white else c.p['ink'],800,ls=1.6)
 c.end()
def shell(c,no,dark=False):
 p=c.p
 c.rect(0,0,W,H,p['bg'])
 c.group('header')
 c.rect(0,0,1440,68,p['panel'])
 c.line(0,68,1440,68)
 brand(c,24,16)
 c.text(259,40,'Рабочее пространство',13,p['dim'])
 c.icon('down',414,28,12,p['dim'])
 c.text(443,40,N[no-1],13,p['ink'],700)
 c.tag(1110,23,'ДИЗАЙН-ПРОТОТИП')
 c.rect(1308,16,40,38,p['panel'],7,p['border']);c.icon('sun' if dark else 'moon',1319,26,17)
 c.circle(1380,35,17,p['active'])
 c.text(1380,40,'Р',13,p['accent'],700,'middle')
 c.end()
 c.group('navigation')
 c.rect(0,69,230,831,p['rail']);c.line(230,69,230,900)
 c.label(25,112,'ПРОСТРАНСТВО')
 c.rect(24,127,182,43,p['panel'],8,p['border']);c.circle(44,149,7,p['accent'])
 c.text(60,154,'Студия кампуса',12,p['ink'],700)
 for i,(idx,ic) in enumerate(NAV):
  y=185+i*48
  if no==idx:c.rect(24,y,182,42,p['active'],7);c.rect(24,y+9,3,24,p['accent'],1)
  c.icon(ic,36,y+12,18,p['accent'] if no==idx else p['sub'])
  c.text(66,y+26,N[idx-1],13,p['accent'] if no==idx else p['ink'],700 if no==idx else 400)
 c.line(24,804,206,804)
 if no==9:c.rect(24,824,182,44,p['active'],7)
 c.icon('settings',36,837,17,p['accent'] if no==9 else p['dim'])
 c.text(65,851,'Настройки',13,p['accent'] if no==9 else p['ink'],700 if no==9 else 400)
 c.end()
def hero(c,k,title,sub,eyebrow=None):
 c.group('page-title')
 c.label(270,110,eyebrow or f'КРОМКА / {k:02}',c.p['accent'])
 c.text(269,154,title,38,c.p['ink'],750,ls=-1.05)
 c.text(270,181,sub,14,c.p['sub'])
 c.end()
ART=[
 ('СИГНАЛ','День открытых студий','17:30 / корпус Б','#df583f','#291d1b','#f2dbc5'),
 ('ВОЛНА','Вечер нового звука','20:00 / зал 04','#bfc4ee','#302c52','#faf5e8'),
 ('ШУМ','Книжный маркет','13:00 / атриум','#d1d6ae','#292f24','#fbf3e0'),
 ('КАДР','Фестиваль короткого метра','19:00 / корпус В','#df9daf','#44262a','#fbefdb'),
 ('РИТМ','Лекция о дизайне','16:00 / студия 07','#e8b866','#3e2716','#fcf0d7'),
 ('НОЧЬ','Сеанс во дворе','21:00 / двор','#576a82','#141d2a','#eaf1f5')
]
def poster(c,x,y,w,h,k=0,mono=False,name=None):
 txt,sub,time,bg,ink,paper=ART[k%len(ART)]
 if c.mono or mono:bg,ink,paper='#c6c8cc','#4a4b51','#ebedef'
 c.add(f'<g transform="translate({x} {y}) scale({w/320:.6f} {h/430:.6f})" id="{name or "poster-art-"+str(len(c.a))}">')
 c.rect(0,0,320,430,bg)
 c.rect(13,13,294,404,None,0,ink,.85,.82)
 c.line(13,46,307,46,ink,.75,.73);c.line(13,359,307,359,ink,.75,.73)
 c.circle(20,25,2.4,ink);c.circle(299,25,2.4,ink)
 c.text(28,33,'ПОЛЕ / 01',9,ink,800,font=MONOF,ls=1.1)
 c.text(291,33,'КУЛЬТУРА',9,ink,700,'end',MONOF,1)
 rng=random.Random(6021+k)
 for _ in range(110):
  xx=rng.uniform(17,301);yy=rng.uniform(49,354)
  c.circle(round(xx,1),round(yy,1),round(rng.uniform(.25,.91),1),ink,opacity=.19)
 if k%3==0:
  for i in range(10):
   xx=70+i*21
   c.path(f'M{xx} 271 Q{29+i*12} {198-i*3} {118+i*7} {130+i*1.6:.1f} T{239-i*4} 199',st=ink,sw=1.35,opacity=.66)
  c.path('M58 258C99 139 180 110 259 142C217 152 184 187 179 221C175 253 209 281 249 278C210 321 156 305 121 275C97 254 73 250 58 258Z',ink)
  c.path('M108 253C149 221 159 201 163 174C170 191 179 203 181 221C177 244 156 260 108 253Z',paper)
  c.path('M201 155l28-28m-21 35 44-27m-62 19 24-37',st=paper,sw=2,opacity=.76)
 elif k%3==1:
  for i in range(12):
   c.path(f'M33 {158+i*10}Q112 {85+i*12} 164 {161+i*9} T288 {161+i*9}',st=ink,sw=1.5)
  c.circle(222,167,42,paper,ink);c.circle(222,167,21,ink);c.circle(222,167,9,bg)
 else:
  for i in range(9):
   c.add(f'<g transform="rotate({-24+6*i} 158 218)">');c.rect(76+i*4,145+i*5,154-i*6,151-i*6,None,18,ink,1.9);c.end()
  c.rect(135,184,55,66,ink,8)
  c.path('M140 230L174 192m-26 46 34-38',st=paper,sw=2)
 c.text(159,112,txt,55 if len(txt)<=5 else 47,ink,800,'middle',FONT,-2.5)
 c.text(24,333,sub.upper(),9,ink,700,font=MONOF,ls=.8)
 c.text(25,388,time.upper(),13,ink,700,font=MONOF,ls=.5)
 c.text(292,402,'K / 26',10,ink,700,'end',MONOF,.8)
 c.end()
def reg(c,dark=False):
 p=c.p;c.rect(0,0,W,H,p['bg'])
 c.rect(22,22,762,856,'#282421' if not c.mono else '#4c4e51',15)
 c.group('welcome')
 brand(c,55,50,1,True)
 c.text(728,78,'ГРАФИЧЕСКАЯ СТУДИЯ / 01',11,'#ebc8b7',700,'end',MONOF,1.1)
 c.line(58,125,746,125,'#77716a',1)
 c.text(58,220,'Афиша',64,'#fcf3e7',800,ls=-1.9);c.text(58,292,'начинается',64,'#fcf3e7',800,ls=-1.9);c.text(58,366,'с кромки.',64,'#f48869',800,ls=-1.9)
 c.text(57,426,'Собери постер для студии,',15,'#e1d3c4');c.text(57,452,'встречи или вечера во дворе.',15,'#e1d3c4')
 c.add('<g transform="rotate(-7 571 507)">')
 c.rect(411,314,271,365,'#1e1b18',4)
 poster(c,421,299,271,365,0)
 c.end()
 for i in range(30):
  c.line(55+i*23,740,55+i*23,747 if i%5 else 754,'#82766c',1)
 c.line(56,766,746,766,'#80766a')
 c.label(55,805,'СТУДИЯ КАМПУСА','#edcbbb');c.label(55,829,'ТЕКСТ • ВЕКТОР • ПЕЧАТЬ','#bfa9a0')
 c.text(738,832,'СИГНАЛ / 01',12,'#edcbbb',800,'end',MONOF)
 c.end()
 c.group('register-form')
 c.rect(1308,16,40,38,p['panel'],7,p['border']);c.icon('sun' if dark else 'moon',1319,26,17)
 c.label(885,167,'СТУДИЯ  /  ЛИЧНЫЙ ПРОФИЛЬ',p['accent'])
 c.text(882,227,'Создай профиль',37,p['ink'],800,ls=-.8)
 c.text(885,263,'Знакомство с рабочим пространством.',14,p['sub'])
 c.input(884,318,380,'Имя','Студент')
 c.input(884,413,380,'Почта','studio@example.test')
 c.input(884,508,380,'Пароль','••••••••••');c.icon('eye',1226,535,19)
 c.text(884,594,'Демонстрационная форма. Ввод не требуется.',12,p['dim'])
 c.button(884,623,380,48,'Создать профиль',True)
 c.button(884,698,380,38,'Войти в демо',False)
 c.line(884,802,1264,802)
 c.label(884,826,'KROMKA / КАМПУСНАЯ ПЕЧАТЬ',p['dim'])
 c.end()
def home(c):
 p=c.p;hero(c,2,'Проекты','Быстрый доступ к рабочим холстам и заготовкам.')
 c.button(1212,104,180,46,'Новый холст',True,'plus')
 c.panel(270,213,1122,279)
 c.group('featured-project')
 c.label(299,248,'ПРОДОЛЖИТЬ / 01',p['accent'])
 c.text(297,301,'СИГНАЛ',51,p['ink'],800,ls=-1.55)
 c.text(300,336,'День открытых студий',16,p['sub'])
 c.text(300,362,'Афиша A3 • 3 слоя • локальная версия',13,p['dim'])
 c.button(299,403,184,40,'Открыть холст',True,'arrow')
 c.rect(650,231,719,243,'#ded1bc' if p is LIGHT else '#383934' if p is DARK else '#dcdde0',9)
 for i in range(0,34):c.line(665+i*20,239,665+i*20,463,p['border'],.9,.7)
 for i in range(0,10):c.line(661,247+i*22,1357,247+i*22,p['border'],.9,.7)
 c.add('<g transform="rotate(5 1056 349)">');poster(c,968,249,150,201,1);c.end()
 c.add('<g transform="rotate(-5 919 350)">');poster(c,846,241,165,221,0);c.end()
 c.label(1121,439,'CAMPUS STUDIO / 2026')
 c.end()
 c.text(270,546,'Недавние холсты',23,p['ink'],750)
 c.text(1388,543,'3 ПРОЕКТА / GRID',11,p['dim'],700,'end',MONOF)
 for j,(k,x) in enumerate([(0,270),(1,651),(2,1032)]):
  c.panel(x,566,360,264); c.rect(x+10,576,340,185,p['soft'],7)
  c.rect(x+116,583,128,171,p['border'],2);poster(c,x+119,583,123,166,k)
  c.text(x+17,792,ART[k][0],18,p['ink'],800,ls=.7)
  c.text(x+17,814,['A3 • сегодня','A4 • 14 дек','1080 × 1350 • 12 дек'][j],11,p['dim'])
  c.icon('arrow',x+313,784,20,p['accent'])
def create(c):
 p=c.p
 hero(c,3,'Новый холст','Выбери размер для печати или задай собственный формат.')
 c.panel(270,222,696,574);c.panel(994,222,398,489)
 c.text(294,263,'Параметры проекта',21,p['ink'],750)
 c.input(294,300,648,'Название проекта','СИГНАЛ')
 c.label(294,397,'ФОРМАТ / ПРЕДУСТАНОВКИ')
 for i,(tag,spec) in enumerate([('A3','297 × 420 мм'),('A4','210 × 297 мм'),('Пост','1080 × 1350 px')]):
  x=294+i*220
  c.rect(x,413,207,80,p['active'] if not i else p['soft'],8,p['accent'] if not i else p['border'])
  c.text(x+14,444,tag,16,p['accent'] if not i else p['ink'],750)
  c.text(x+14,470,spec,12,p['sub'])
 c.input(294,530,201,'Ширина','297',suffix='мм');c.input(517,530,201,'Высота','420',suffix='мм')
 c.input(741,530,201,'Разрешение','300',suffix='dpi')
 c.input(294,620,291,'Ориентация','Вертикальная');c.icon('down',556,645,16)
 c.input(615,620,327,'Поля безопасности','12',suffix='мм')
 c.icon('info',294,727,18,p['accent']);c.text(321,741,'Элементы за пунктиром могут обрезаться при печати.',13,p['sub'])
 c.label(1021,256,'ПРЕДПРОСМОТР')
 c.rect(1020,278,345,338,p['soft'],9)
 c.rect(1099,290,185,304,p['panel'],2,p['border'])
 c.add(f'<rect x="1117" y="310" width="149" height="264" rx="0" fill="none" stroke="{p["accent"]}" stroke-width="1.25" stroke-dasharray="6 5"/>')
 c.line(1192,365,1192,513,p['border']);c.line(1157,439,1226,439,p['border'])
 c.text(1192,450,'A3',24,p['ink'],800,'middle',MONOF)
 c.text(1192,491,'ПОРТРЕТ',11,p['dim'],700,'middle',MONOF)
 c.text(1022,654,'297 × 420 мм / 300 dpi',13,p['sub'])
 c.tag(1020,673,'ПЕЧАТЬ');c.tag(1089,673,'ПОЛЯ 12 ММ')
 c.button(1180,768,212,48,'Создать холст',True,'plus')
def editor(c):
 p=c.p
 hero(c,4,'СИГНАЛ','A3 • 297 × 420 мм • холст 01','КРОМКА / РЕДАКТОР')
 c.button(1212,104,180,46,'Экспорт',True,'upload')
 c.button(1080,104,114,46,'Отменить',False,'undo')
 c.panel(270,205,1122,630,p['panel'])
 c.panel(290,226,79,567,p['panel'])
 c.label(306,247,'TOOL')
 for j,(v,ic) in enumerate([('V','edit'),('T','text'),('R','square'),('S','shapes'),('C','crop')]):
  yy=268+j*63;c.rect(302,yy,55,49,p['active'] if j==1 else p['soft'],7)
  c.icon(ic,314,yy+13,21,p['accent'] if j==1 else p['dim']);c.text(349,yy+39,v,8,p['dim'],600,'end',MONOF)
 c.line(300,606,355,606)
 c.icon('fit',316,631,20);c.icon('sliders',316,686,20)
 c.rect(390,227,704,566,p['soft'],7)
 for i in range(28):c.line(402+i*24,227,402+i*24,793,p['border'],.65,.62)
 for i in range(23):c.line(390,244+i*24,1094,244+i*24,p['border'],.65,.62)
 c.rect(598,263,289,474,p['border'],2);poster(c,596,258,289,474)
 c.add(f'<rect x="607" y="325" width="266" height="73" rx="1" fill="none" stroke="{p["accent"]}" stroke-width="1.25" stroke-dasharray="4 4"/>')
 for x in (607,873):
  for y in (325,398):c.rect(x-2,y-2,4,4,p['panel'],1,p['accent'])
 c.tag(407,248,'ХОЛСТ 01')
 c.button(908,744,61,32,'64%');c.button(980,744,96,32,'Вписать')
 c.panel(1112,226,259,567)
 c.label(1126,251,'СВОЙСТВА')
 c.text(1128,288,'Заголовок',19,p['ink'],750)
 c.input(1128,323,223,'Текст','СИГНАЛ')
 c.input(1128,398,223,'Семейство','DejaVu Sans')
 c.input(1128,474,104,'Размер','68',suffix='pt');c.input(1244,474,107,'Интервал','−2')
 c.line(1127,548,1355,548)
 c.label(1128,573,'СЛОИ / 03')
 for i,(n,ic) in enumerate([('Заголовок','text'),('Орнамент','shapes'),('Фон','square')]):
  yy=591+i*48;c.rect(1127,yy,224,40,p['active'] if i==0 else p['soft'],6)
  c.icon(ic,1138,yy+12,16,p['accent'] if not i else p['dim'])
  c.text(1163,yy+25,n,12,p['ink'])
  c.icon('eye',1326,yy+12,14,p['dim'])
 c.label(1126,768,'СОСТОЯНИЕ / ДЕМО',p['accent'])
 c.text(283,820,'Холст 01 / поля 12 мм. Для печати проверь контрольный блок справа.',11,p['dim'])
def catalog(c,no):
 p=c.p; assets=no==5
 hero(c,no,'Библиотека ассетов' if assets else 'Шаблоны кампуса','Оригинальные векторные элементы для твоего проекта.' if assets else 'Выбери заготовку и продолжи в своём холсте.')
 c.rect(1092,104,300,44,p['panel'],8,p['border']);c.icon('search',1106,116,17);c.text(1130,132,'Поиск по названию',13,p['dim'])
 chipnames=('Все объекты','Орнаменты','Символы','Наборы') if assets else ('Все шаблоны','Афиши','Соцсети','Обложки')
 for i,n in enumerate(chipnames):
  x=270+i*134;c.rect(x,218,122,34,p['active'] if i==0 else p['panel'],5,p['border'])
  c.text(x+61,240,n,12,p['accent'] if i==0 else p['ink'],750 if i==0 else 400,'middle')
 for k in range(6):
  col=k%3; row=k//3; x=270+col*378;y=277+row*278;w=366
  c.panel(x,y,w,263)
  c.rect(x+9,y+8,w-18,147,p['soft'],7)
  if assets:
   colr=ART[k][3] if not c.mono else '#bfc1c4'; ink=ART[k][4] if not c.mono else '#54565b'
   c.rect(x+102,y+19,160,127,colr,3)
   c.circle(x+181,y+82,47,None,ink,1.3)
   for i in range(6):
    c.add(f'<g transform="rotate({i*30+k*7} {x+181} {y+82})">')
    if k%2:c.rect(x+159,y+44,44,74,None,8,ink,1.9)
    else:c.path(f'M{x+138} {y+84}Q{x+180} {y+14} {x+223} {y+84}Q{x+182} {y+108} {x+138} {y+84}Z',st=ink,sw=1.7)
    c.end()
   c.circle(x+181,y+82,7,ink)
  else:
   poster(c,x+131,y+15,102,136,k)
  n=['Импульс','Орбита','Решётка','Метка','Луч','Пересечение'][k] if assets else [a[0] for a in ART][k]
  c.text(x+17,y+181,n,18,p['ink'],800)
  c.text(x+w-18,y+182,('SVG / 01' if assets else 'A3 / ПОРТРЕТ'),10,p['dim'],600,'end',MONOF)
  if k==0:
   c.button(x+5,y+183,310,46,'Добавить на холст' if assets else 'Использовать шаблон',True,'plus' if assets else 'arrow')
  else:
   c.rect(x+11,y+197,162,28,p['soft'],6)
   c.icon('eye',x+20,y+205,13,p['dim'])
   c.text(x+39,y+216,'Только пример',11,p['dim'],600)

def hist(c):
 p=c.p;hero(c,7,'История проекта','Локальные снимки «СИГНАЛ». Восстановление не удаляет текущую версию.')
 c.panel(270,221,864,610);c.panel(1155,221,237,610)
 c.text(296,260,'Хронология',22,p['ink'],750)
 c.text(1108,257,'3 СОСТОЯНИЯ',11,p['dim'],600,'end',MONOF)
 L=[('R03','Версия перед экспортом','17:41 сегодня','Актуальная','Текст + орнамент + фон'),
    ('R02','Доработка заголовка','17:34 сегодня','Снимок','Изменён текстовый слой'),
    ('R01','Создан холст','17:22 сегодня','Снимок','Базовая сетка и поля')]
 for i,(n,t,tm,k,sub) in enumerate(L):
  y=283+i*160
  c.rect(288,y,826,137,p['active'] if i==0 else p['soft'],8,p['border'])
  poster(c,308,y+9,82,113,0 if i<2 else 4)
  c.text(414,y+42,t,20,p['ink'],750)
  c.text(414,y+71,tm+' • '+sub,13,p['sub'])
  c.tag(415,y+92,n,p['panel']);c.text(1089,y+43,k,12,p['accent'],750,'end')
  if i>0:c.button(929,y+75,160,39,'Восстановить',False,'undo')
 c.label(1172,253,'ТЕКУЩАЯ ВЕРСИЯ')
 c.button(1172,272,205,44,'Назад в редактор',True,'back')
 c.rect(1172,343,203,305,p['soft'],7)
 poster(c,1191,372,165,246,0)
 c.text(1172,686,'СИГНАЛ',18,p['ink'],800)
 c.text(1172,714,'R03 / А3 / 3 слоя',12,p['sub'])
 c.text(1172,756,'Версии демонстрационные.',12,p['dim'])
 c.text(1172,777,'Это макет истории.',12,p['dim'])
def exp(c):
 p=c.p;hero(c,8,'Экспорт афиши','Проверь поля и выбери формат для печати или публикации.')
 c.panel(270,222,687,611);c.panel(978,222,414,611)
 c.label(297,254,'МАКЕТ / ПРЕДПРОСМОТР')
 c.rect(294,274,637,537,p['soft'],8)
 c.rect(442,298,342,488,None,0,p['accent'],.9)
 poster(c,452,308,322,467,0)
 for x,y in [(438,294),(788,294),(438,791),(788,791)]:
  c.line(x-7,y,x+7,y,p['dim'],.9);c.line(x,y-7,x,y+7,p['dim'],.9)
 c.text(1000,263,'Настройки вывода',22,p['ink'],750)
 c.input(1000,300,371,'Имя файла','signal-a3')
 c.label(1000,391,'ФОРМАТ')
 for i,(t,s) in enumerate([('PDF','Печать'),('SVG','Вектор'),('PNG','Экран')]):
  x=1000+i*125
  c.rect(x,408,115,68,p['active'] if not i else p['soft'],8,p['accent'] if not i else p['border'])
  c.text(x+13,434,t,15,p['accent'] if not i else p['ink'],750,font=MONOF)
  c.text(x+13,459,s,11,p['sub'])
 c.line(1000,509,1370,509)
 c.text(1000,546,'Линии реза и поля',13,p['ink'],650);c.switches(1327,528)
 c.text(1000,578,'Векторный текст',13,p['ink'],650);c.switches(1327,560)
 c.line(1000,604,1370,604)
 for j,t in enumerate(['Поля 12 мм учтены','Текст остаётся векторным']):
  c.icon('check',1002,624+j*31,17,p['accent']);c.text(1031,638+j*31,t,13,p['sub'])
 c.button(1000,752,152,48,'Назад',False,'back');c.button(1172,752,204,48,'Экспортировать',True,'upload')
def prefs(c,dark=False):
 p=c.p;hero(c,9,'Настройки студии','Управляй темой и тем, как редактор сохраняет работу.')
 c.panel(270,222,1122,610)
 c.text(295,268,'Интерфейс',21,p['ink'],750)
 c.text(295,298,'Общий стиль для проектов, библиотеки и редактора.',13,p['sub'])
 for j,(t,k) in enumerate([('Светлая',LIGHT),('Тёмная',DARK)]):
  x=296+j*255;on=dark==(j==1)
  c.rect(x,329,230,155,p['active'] if on else p['soft'],9,p['accent'] if on else p['border'])
  c.rect(x+13,343,204,99,k['bg'],7,k['border'])
  c.rect(x+13,343,204,20,k['panel'],7);c.rect(x+22,370,41,62,k['rail'],4)
  c.rect(x+74,374,130,21,k['panel'],4);c.rect(x+74,402,76,23,k['panel'],4);c.rect(x+159,402,45,23,k['button'],4)
  c.text(x+13,467,t,13,p['accent'] if on else p['ink'],750)
  if on:c.icon('check',x+191,451,16,p['accent'])
 c.line(296,511,1365,511);c.text(296,552,'Работа с проектами',21,p['ink'],750)
 for j,(t,s,on) in enumerate([('Автосохранение','Создаёт локальные снимки во время работы.',True),('Контуры безопасности','Показывает границы печати на холсте.',True),('Компактная панель','Уменьшает расстояния в списках проектов.',False)]):
  y=577+j*64;c.text(296,y,t,14,p['ink'],700);c.text(296,y+25,s,12,p['sub']);c.switches(1319,y-14,on);c.line(296,y+36,1365,y+36)
 c.button(1172,752,204,48,'Сохранить',True,'check')
 c.label(297,803,'ПАРАМЕТРЫ / ДИЗАЙН-ПРОТОТИП',p['accent'])
def make_screen(k,theme,wire=False):
 p=MONO if wire else LIGHT if theme=='Light' else DARK
 c=Canvas(p,f'{N[k-1]} / {theme}',mono=wire)
 if k==1:reg(c,theme=='Dark')
 else:
  shell(c,k,theme=='Dark')
  if k==5 or k==6:catalog(c,k)
  elif k==9:prefs(c,theme=='Dark')
  else:{2:home,3:create,4:editor,7:hist,8:exp}[k](c)
 if wire:
  c.group('wireframe-label');c.rect(22,5,222,24,'#434951',4);c.text(33,21,'ДЕТАЛЬНАЯ СХЕМА / HI-FI',10,'#ffffff',700,font=MONOF);c.end()
 return c
def low(k):
 p=MONO;c=Canvas(p,f'Черновая схема — {N[k-1]}',mono=True)
 if k==1:
  c.rect(0,0,W,H,p['bg']);c.rect(25,25,756,850,p['soft'],9,p['border'])
  c.label(62,95,'АФИША / ПРИМЕР ПРИМЕНЕНИЯ');c.rect(123,214,544,468,p['neutral'],2)
  c.line(123,214,667,682,p['border']);c.line(667,214,123,682,p['border'])
  c.text(875,234,N[k-1],35,p['ink'],750)
  for j in range(3):c.panel(880,310+j*89,380,52);c.label(899,341+j*89,['ИМЯ','ПОЧТА','ПАРОЛЬ'][j])
  c.button(882,613,380,45,'Создать профиль',True);c.button(882,681,380,36,'Войти в демо')
 else:
  shell(c,k)
  c.text(270,155,N[k-1],36,p['ink'],750)
  L={
    2:[(270,219,1122,270,'КРУПНЫЙ ПРЕВЬЮ ХОЛСТА'),(270,550,356,228,'ПРОЕКТ 01'),(651,550,356,228,'ПРОЕКТ 02'),(1032,550,360,228,'ПРОЕКТ 03')],
    3:[(270,219,696,558,'ПАРАМЕТРЫ • РАЗМЕР • ПОЛЯ'),(994,219,398,485,'ПРЕДПРОСМОТР РАЗМЕРА')],
    4:[(270,217,99,580,'TOOL'),(389,217,705,580,'ХОЛСТ'),(1112,217,259,580,'СВОЙСТВА / СЛОИ')],
    5:[(270+378*(j%3),259+265*(j//3),359,234,'АССЕТ') for j in range(6)],
    6:[(270+378*(j%3),259+265*(j//3),359,234,'ШАБЛОН') for j in range(6)],
    7:[(270,222,874,592,'СПИСОК ВЕРСИЙ'),(1158,222,232,592,'ТЕКУЩАЯ ВЕРСИЯ')],
    8:[(270,222,687,602,'ПРЕДПРОСМОТР'),(978,222,414,602,'ФОРМАТ / ВЫВОД')],
    9:[(270,222,1122,592,'ТЕМЫ / ПАРАМЕТРЫ СТУДИИ')]
  }[k]
  for x,y,w,h,t in L:
   c.panel(x,y,w,h,p['soft']);c.label(x+13,y+26,t)
   if w>200:
    c.rect(x+13,y+44,w-26,h-59,p['panel'],5,p['border'])
    for j in range(3):c.line(x+28,y+67+j*14,x+12+min(w-35,135+j*19),y+67+j*14,p['neutral'],4)
  c.button(1201,103,191,43,'Основное действие',True,'arrow')
 c.rect(22,5,221,24,'#434951',4)
 c.text(33,21,'ЧЕРНОВАЯ СХЕМА / LO-FI',10,'#ffffff',700,font=MONOF)
 return c
def kit(theme):
 p=LIGHT if theme=='Light' else DARK
 c=Canvas(p,'UI-kit '+theme)
 c.rect(0,0,W,H,p['bg']);brand(c,44,34,1.2)
 c.label(44,126,'ДИЗАЙН-СИСТЕМА / 01',p['accent'])
 c.text(43,179,'UI-kit / '+('светлый' if theme=='Light' else 'тёмный'),44,p['ink'],780,ls=-.8)
 c.text(46,214,'Два режима. Одинаковая геометрия, самостоятельные цвета и видимые состояния.',14,p['sub'])
 c.group('tokens')
 for i,(n,key) in enumerate([('Фон','bg'),('Поверхность','panel'),('Текст','ink'),('Граница','border'),('Выделение','active'),('Кнопка','button')]):
  x=45+i*226
  c.panel(x,245,207,126);c.rect(x+9,254,189,62,p[key],5,p['border'])
  c.text(x+13,339,n,13,p['ink'],700);c.text(x+13,357,p[key].upper(),11,p['dim'],400,font=MONOF)
 c.end()
 c.panel(45,398,702,420);c.panel(772,398,623,420)
 c.text(66,441,'Кнопки и переключатели',21,p['ink'],750)
 for i,t in enumerate(['Обычная','Наведение','Фокус','Недоступно']):
  y=468+i*66;c.label(68,y+21,t.upper())
  c.button(224,y,180,39,'Сохранить',True,'check')
  c.button(434,y,136,39,'Отмена')
  if i==1:c.rect(224,y,180,39,None,8,p['accent'],2)
  if i==2:c.rect(220,y-4,188,47,None,10,p['accent'],2)
  if i==3:c.rect(224,y,180,39,p['panel'],8,opacity=.79);c.text(313,y+25,'Сохранить',12,p['dim'],600,'middle')
  c.switches(640,y+7,i%3!=0)
 c.text(67,771,'Геометрия: 44 px контроль, радиус 8 px, сетка 4/8/16.',12,p['dim'])
 c.text(794,441,'Поля и обратная связь',21,p['ink'],750)
 c.input(796,478,284,'Обычное','СИГНАЛ');c.input(1087,478,284,'Заполненное','signal-a3')
 c.input(796,579,284,'Ошибка','0',True,suffix='мм')
 c.text(797,654,'Введи ширину больше нуля.',12,p['accent'])
 c.input(1087,579,284,'Выбор','PDF')
 c.icon('down',1341,600,18)
 c.rect(795,688,576,75,p['active'],9,p['border'])
 c.icon('check',816,712,21,p['accent']);c.text(851,717,'Версия сохранена',15,p['ink'],700)
 c.text(851,743,'Сообщение видно и читается без цветовых подсказок.',13,p['sub'])
 return c
def mood():
 p=LIGHT;c=Canvas(p,'Moodboard Кромка')
 c.rect(0,0,W,H,'#f4eade');brand(c,45,34,1.1)
 c.label(48,121,'СЕВЕРНЫЙ ПЛАКАТ / 01',p['accent'])
 c.text(45,173,'Плакатная студия',50,p['ink'],800,ls=-2)
 c.text(48,212,'Пространство тихое. Холст громкий. Действия видны с первого взгляда.',15,p['sub'])
 c.rect(45,254,754,574,'#282421',11)
 c.text(67,291,'01 / СИГНАЛ',13,'#edcbbb',750,font=MONOF)
 c.add('<g transform="rotate(-4 306 522)">');poster(c,121,301,318,431);c.end()
 c.add('<g transform="rotate(6 542 562)">');poster(c,445,389,257,358,5);c.end()
 c.text(71,793,'Сетка, тушь и один горячий цвет — исходные векторные композиции.',12,'#f4d8c6')
 c.panel(823,254,574,284)
 c.label(844,284,'НАСТРОЕНИЕ / МАТЕРИАЛЫ')
 c.text(844,324,'Графит + бумага + коралл',27,p['ink'],800,ls=-.7)
 for i,(v,n) in enumerate([('#282421','ТУШЬ'),('#eadac4','БУМАГА'),('#df583f','КОРАЛЛ'),('#bfc4ee','АКЦЕНТ')]):
  x=844+i*125;c.rect(x,352,108,116,v,5,p['border']);c.text(x,491,n,11,p['sub'],700,font=MONOF)
 c.text(843,519,'Горячий цвет обозначает действие или выделение.',12,p['sub'])
 c.panel(823,562,574,266)
 c.label(845,594,'АЛЬТЕРНАТИВЫ / ВЫБОР')
 for j,(t,n,code) in enumerate([('Редакционная','Выбрана: чёткий контраст инструментов и афиши.','A'),('Неоновая','Отклонена: активные панели спорят с холстом.','B'),('Стеклянная','Отклонена: прозрачность мешает чтению.','C')]):
  y=619+j*58;c.rect(844,y,39,36,p['active'] if j==0 else p['soft'],5);c.text(864,y+23,code,12,p['accent'] if j==0 else p['dim'],800,'middle',MONOF)
  c.text(900,y+13,t,13,p['ink'],750);c.text(900,y+31,n,12,p['dim'])
 return c
def routes():
 nav=[]
 for i,(idx,_) in enumerate(NAV):nav.append(dict(x=24,y=185+i*48,w=182,h=42,target=f'S{idx:02d}',name=N[idx-1]))
 nav.append(dict(x=24,y=824,w=182,h=44,target='S09',name='Настройки'))
 action={1:[(884,623,380,48,2,'Создать профиль'),(884,698,380,38,2,'Войти в демо')],2:[(1212,104,180,46,3,'Новый холст'),(299,403,184,40,4,'Открыть холст')],3:[(1180,768,212,48,4,'Создать холст')],4:[(1212,104,180,46,8,'Экспорт')],5:[(275,460,310,46,4,'Добавить на холст')],6:[(275,460,310,46,4,'Использовать шаблон')],7:[(1172,272,205,44,4,'Назад в редактор')],8:[(1172,752,204,48,'ExportSuccess','Экспортировать'),(1000,752,152,48,4,'Назад')],9:[(1172,752,204,48,2,'Сохранить')]}
 return {'frame':{'width':W,'height':H},'themes':['Light','Dark'],'commonNavigation':nav,'themeSwitch':{'x':1308,'y':16,'w':40,'h':38,'target':'same-screen-other-theme'},'screens':[{'id':f'S{k:02d}','slug':n,'title':N[k-1],'path':f'design/export/screens/S{k:02d}_{n}_{{theme}}.svg','actions':[dict(x=x,y=y,w=w,h=h,target=f'S{t:02d}' if isinstance(t,int) else t, name=l, action='NODE' if isinstance(t,int) else 'OVERLAY') for x,y,w,h,t,l in action[k]]} for k,n in enumerate(S,1)]}
def build(limit=9):
 for k,slug in enumerate(S[:limit],1):
  for theme in ('Light','Dark'):
   c=make_screen(k,theme);c.save(EXP/'screens'/f'S{k:02d}_{slug}_{theme}.svg')
  low(k).save(EXP/'prototypes'/f'WF_S{k:02d}_{slug}_LoFi.svg')
  make_screen(k,'Light',True).save(EXP/'prototypes'/f'WF_S{k:02d}_{slug}_HiFi.svg')
 for theme in ('Light','Dark'):kit(theme).save(EXP/'ui-kits'/f'UI_Kit_{theme}.svg')
 mood().save(EXP/'ui-kits'/'Moodboard.svg')
 (D/'screen-map.json').write_text(json.dumps(routes(),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def raster():
 home=D/'.render-cache';home.mkdir(exist_ok=True)
 env=dict(os.environ,HOME=str(home),XDG_CACHE_HOME=str(home/'cache'),XDG_CONFIG_HOME=str(home/'config'),TMPDIR=str(home))
 jobs=list(EXP.glob('screens/*.svg'))+list(EXP.glob('ui-kits/*.svg'))
 def render(s):
  out=s.with_suffix('.png')
  p=subprocess.run(['inkscape',str(s),'--export-filename='+str(out),'--export-width=960'],stdout=subprocess.PIPE,stderr=subprocess.PIPE,env=env)
  if p.returncode!=0 or not out.exists():raise RuntimeError(f'{s}: {p.stderr.decode()}')
  return str(out.name)
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
  print('Preview render:',', '.join(pool.map(render,jobs)))
if __name__=='__main__':
 build(int(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1].isdigit() else 9)
 if '--png' in sys.argv:raster()

