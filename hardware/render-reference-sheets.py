import sys,pathlib,json,math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,Polygon,Circle,Arc
repo=pathlib.Path(__file__).resolve().parents[1]
out=repo/'hardware/schematics';out.mkdir(parents=True,exist_ok=True)
from matplotlib.backends.backend_pdf import PdfPages
combined_pdf=PdfPages(out/'complete-circuit-reference.pdf')
net=json.loads((repo/'hardware/netlist.json').read_text())
ink='#20352e';wire='#326d58';muted='#52635b'
def setup(w,h,xmax,ymax):
 fig,ax=plt.subplots(figsize=(w,h));fig.patch.set_facecolor('white');ax.set_facecolor('white');ax.set_xlim(0,xmax);ax.set_ylim(0,ymax);ax.axis('off');return fig,ax
def line(ax,x1,y1,x2,y2,c=wire,lw=1.4):ax.plot([x1,x2],[y1,y2],color=c,lw=lw)
def label(ax,x,y,s,size=10,**kw):ax.text(x,y,s,fontsize=size,color=ink,va='center',**kw)
def resistor(ax,x,y,labeltxt):
 line(ax,x,y+.38,x,y+.2);ax.add_patch(Rectangle((x-.10,y-.2),.20,.4,fill=False,edgecolor=ink,lw=1.3));line(ax,x,y-.2,x,y-.38);label(ax,x+.17,y,labeltxt,9)
def led(ax,x,y,color,ref,size=9):
 line(ax,x,y+.30,x,y+.17)
 ax.add_patch(Polygon([[x-.14,y+.17],[x+.14,y+.17],[x,y-.13]],closed=True,facecolor=color,edgecolor=ink,lw=1.1))
 line(ax,x-.17,y-.13,x+.17,y-.13,c=ink);line(ax,x,y-.13,x,y-.38)
 ax.annotate('',xy=(x+.44,y+.32),xytext=(x+.24,y+.12),arrowprops=dict(arrowstyle='->',color=ink,lw=.8))
 ax.annotate('',xy=(x+.47,y+.16),xytext=(x+.27,y-.04),arrowprops=dict(arrowstyle='->',color=ink,lw=.8))
 label(ax,x+.52,y,ref,size)
def cap(ax,x,y,ref,val,top='+5V',polar=False):
 label(ax,x,y+.76,top,10,ha='center');line(ax,x,y+.60,x,y+.13)
 line(ax,x-.23,y+.13,x+.23,y+.13,c=ink);line(ax,x-.23,y-.02,x+.23,y-.02,c=ink)
 line(ax,x,y-.02,x,y-.55);label(ax,x,y-.73,'GND',10,ha='center')
 label(ax,x+.32,y+.18,ref,10);label(ax,x+.32,y-.15,val,9)
 if polar:label(ax,x-.4,y+.23,'+',12);label(ax,x-.4,y-.12,'−',12)
def save(fig,name):
 for ext in ['svg','png','pdf']:fig.savefig(out/f'{name}.{ext}',dpi=180,bbox_inches='tight',facecolor='white')
 combined_pdf.savefig(fig,bbox_inches='tight',facecolor='white')
 plt.close(fig)
palette={'red':'#e35b4d','green':'#72b76d','yellow':'#ebcd57','blue':'#6cace0'}
fig,ax=setup(15,15,15.8,15.8)
label(ax,.35,15.40,'ATmega8 LED Tree Lamp — 30-LED electrical matrix',17)
label(ax,.35,14.98,'Independent reference drawing · physical DIP-28 pins · not a Cirkit Designer export',10)
for c,col in enumerate([(24,'PC1'),(25,'PC2'),(26,'PC3'),(3,'PD1'),(27,'PC4'),(28,'PC5')]):
 label(ax,2+c*2.24,14.5,f'K{c+1}: {col[0]}/{col[1]}',11,ha='center')
for r,(pin,port) in enumerate([(11,'PD5'),(12,'PD6'),(13,'PD7'),(14,'PB0'),(15,'PB1')]):
 y=13.8-r*2.53
 label(ax,.12,y+.24,f'S{r+1}',13);label(ax,.12,y-.08,f'{pin}/{port}',9)
 line(ax,.9,y,13.2,y)
 for c in range(6):
  b=net['branches'][r*6+c];x=2+c*2.24
  ax.add_patch(Circle((x,y),.035,color=wire))
  line(ax,x,y,x,y-.2);resistor(ax,x,y-.58,f"{b['resistor']}  {b['ohms']} Ω")
  line(ax,x,y-.96,x,y-1.10);led(ax,x,y-1.40,palette[b['color']],b['led'])
  line(ax,x,y-1.78,x,y-1.95);label(ax,x,y-2.10,b['column'],10,ha='center')
label(ax,.35,.47,'Each path: S row → Rn → Ln anode; Ln cathode → K column. Identical K labels are the same net.',10)
label(ax,.35,.13,'R4/R8/R16/R20/R28 = 680 Ω; all other LED resistors = 1 kΩ. Electrical rows differ from visible branch tiers.',10)
save(fig,'matrix-reference')
fig,ax=setup(18,12,18,12)
label(ax,.25,11.65,'ATmega8 LED Tree Lamp — power, controls and DIP-28 pinout',18)
label(ax,.25,11.22,'Independent reference drawing · named nets join electrically · no simulation claim',10)
# Physical DIP-28, top view
ax.add_patch(Rectangle((2.5,1.25),2.65,9.1,fill=False,edgecolor=ink,lw=1.8))
ax.add_patch(Arc((3.825,10.35),.7,.6,theta1=180,theta2=360,edgecolor=ink,lw=1.4))
label(ax,3.825,6.05,'U1',16,ha='center');label(ax,3.825,5.60,'ATmega8A-PU',11,ha='center')
label(ax,3.825,5.25,'DIP-28',10,ha='center');label(ax,3.825,4.88,'Top view',10,ha='center')
for p in range(1,29):
 item=net['pins'][p-1];left=p<=14;k=p-1 if left else 28-p;y=9.95-k*.63
 if left:
  line(ax,2.1,y,2.5,y);label(ax,2.66,y,str(p),8);label(ax,2.0,y,item['net'],9,ha='right')
 else:
  line(ax,5.15,y,5.55,y);label(ax,4.99,y,str(p),8,ha='right');label(ax,5.65,y,item['net'],9)
label(ax,.3,.58,'NC: 2/PD0, 9/PB6, 10/PB7, 16/PB2. 17–19 are reserved for ISP.',9)
label(ax,.3,.22,'Internal 1 MHz clock; no crystal. UART disabled because PD1 is K4.',9)
# Module, daughterboard internal unknown
ax.add_patch(Rectangle((7.6,8.6),4.5,2.05,fill=False,edgecolor=ink,lw=1.3))
label(ax,7.85,10.35,'USB1 · Type-C 5 V input board',11)
label(ax,7.85,9.95,'USB1.R1: one added 5.1 kΩ',10)
label(ax,7.85,9.60,'Internal CC1/CC2 topology unverified',9)
label(ax,7.85,9.24,'Do not infer two independent CC resistors',9)
line(ax,12.1,10.05,13,10.05);label(ax,13.1,10.05,'VBUS → +5V',11)
line(ax,12.1,8.94,13,8.94);label(ax,13.1,8.94,'GND',11)
# reset resistor
label(ax,16.1,10.55,'+5V',10,ha='center');line(ax,16.1,10.35,16.1,9.98);resistor(ax,16.1,9.6,'R_RESET\n10 kΩ')
line(ax,16.1,9.22,16.1,8.9);label(ax,16.1,8.65,'RESET · pin 1',10,ha='center')
# Four capacitors
for x,ref,val,top,polar in [(8.1,'C1','100 nF','+5V',False),(10.55,'C2','100 nF','+5V',False),(13.0,'C3','100 nF','AREF',False),(15.55,'C4','47 µF / 16 V','+5V',True)]:
 cap(ax,x,6.8,ref,val,top,polar)
label(ax,8.1,5.65,'Pins 7–8',9,ha='center');label(ax,10.55,5.65,'Pins 20–22',9,ha='center');label(ax,13,5.65,'Pin 21 → GND',9,ha='center');label(ax,15.55,5.65,'Input bulk',9,ha='center')
label(ax,7.6,5.05,'AREF is not directly connected to +5V. All GND labels join the common ground.',10)
# Pot control
label(ax,8.6,4.2,'RV1 · 10 kΩ',11,ha='center');label(ax,8.6,3.7,'+5V',10,ha='center')
line(ax,8.6,3.5,8.6,3.1);resistor(ax,8.6,2.72,'')
line(ax,8.6,2.34,8.6,1.65);label(ax,8.6,1.4,'GND',10,ha='center')
ax.annotate('',xy=(8.72,2.72),xytext=(9.35,2.72),arrowprops=dict(arrowstyle='->',color=wire,lw=1.3))
line(ax,9.35,2.72,9.8,2.72);label(ax,9.98,2.72,'POT_WIPER\npin 23 / ADC0',9)
# Button
label(ax,12.45,4.2,'SW1 · momentary N.O.',11,ha='center')
label(ax,12.45,3.7,'BUTTON · pin 4',10,ha='center')
line(ax,12.45,3.5,12.45,2.95);ax.add_patch(Circle((12.45,2.95),.055,fill=False,edgecolor=ink))
ax.add_patch(Circle((12.45,2.42),.055,fill=False,edgecolor=ink));line(ax,12.52,2.92,12.70,2.5,c=ink)
line(ax,12.45,2.36,12.45,1.65);label(ax,12.45,1.4,'GND',10,ha='center')
# Toggle center off
label(ax,15.95,4.2,'SW2 · ON-OFF-ON',11,ha='center')
label(ax,15.05,3.7,'SLOW\npin 5',9,ha='center');label(ax,16.95,3.7,'FAST\npin 6',9,ha='center')
line(ax,15.05,3.4,15.05,3.05);line(ax,16.95,3.4,16.95,3.05)
for x in [15.05,16.95]:ax.add_patch(Circle((x,3.02),.06,fill=False,edgecolor=ink))
ax.add_patch(Circle((16,2.35),.06,fill=False,edgecolor=ink));line(ax,16,2.41,16,2.95,c=ink)
line(ax,16,2.29,16,1.65);label(ax,16,1.4,'GND common',10,ha='center')
label(ax,12.6,.76,'PD2/PD3/PD4 use internal pullups. Center toggle position leaves both contacts open.',9,ha='center')
label(ax,12.6,.36,'During direct ESP32 ISP: use 3.3 V. Remove ALL programmer wires before normal 5 V power.',9,ha='center')
save(fig,'power-controls-reference')
# Scope-level overview, not substituted for the sheets
fig,ax=setup(14,8,14,8)
label(ax,.4,7.55,'ATmega8 LED Tree Lamp — circuit overview',18)
label(ax,.4,7.12,'Reference architecture; use the detailed sheets for every component and physical pin.',10)
blocks=[(.5,4.5,3.4,1.5,'USB1 / C4\n5 V Type-C supply\nCC topology unverified'),(.5,1.4,3.4,1.8,'Controls\nRV1 10 kΩ / SW1 / SW2\nADC0 + internal pullups'),(5,2.6,3.5,2.7,'U1 ATmega8A-PU\nInternal 1 MHz\nC1/C2/C3 + R_RESET\nTimer1 scan / PWM\nEEPROM mode journal'),(10,2.6,3.5,2.7,'30 LED matrix\n5 anode rows × 6 columns\n30 individual resistors\n5 × 680 Ω + 25 × 1 kΩ\nNo external driver')]
for x,y,w,h,t in blocks:ax.add_patch(Rectangle((x,y),w,h,fill=False,edgecolor=ink,lw=1.6));label(ax,x+w/2,y+h/2,t,11,ha='center',linespacing=1.7)
ax.annotate('+5V / GND',xy=(5,4.85),xytext=(3.95,5.5),fontsize=9,arrowprops=dict(arrowstyle='->',color=wire))
ax.annotate('inputs',xy=(5,3.05),xytext=(3.95,2.3),fontsize=9,arrowprops=dict(arrowstyle='->',color=wire))
ax.annotate('S1–S5 / K1–K6',xy=(10,4.0),xytext=(8.62,4.0),fontsize=8,arrowprops=dict(arrowstyle='->',color=wire))
label(ax,.5,.55,'Hand-cut perfboard + enamelled wire · brown PLA Stone body and cover · no battery or charger',11)
save(fig,'circuit-overview')
# Physical front placement, clearly distinct from electrical row layout
fig,ax=setup(9,10,10,11)
label(ax,.3,10.55,'Physical LED placement — front view',16)
label(ax,.3,10.12,'Matches the six visible tiers; not the electrical row arrangement.',10)
points=[(5,9.35)]
for n,y,w in [(3,8.2,3.2),(5,6.95,5.1),(6,5.65,6.5),(7,4.3,7.9),(8,2.9,9.0)]:
 xs=[5-w/2+k*w/(n-1) for k in range(n)]
 if n==8:xs=[.5,1.6,2.7,3.8,6.2,7.3,8.4,9.5]
 points.extend((x,y) for x in xs)
for i,(x,y) in enumerate(points,1):
 b=net['branches'][i-1];ax.add_patch(Circle((x,y),.19,color=palette[b['color']],ec=ink));label(ax,x,y-.38,f'L{i}',9,ha='center')
ax.add_patch(Rectangle((4.3,.85),1.4,1.75,fill=False,edgecolor=ink));label(ax,5,1.75,'U1\ntrunk',10,ha='center')
label(ax,.3,.34,'L labels are documentation references; physical board has no numbered silkscreen.',9)
for ext in ['svg','png','pdf']:fig.savefig(repo/'hardware'/f'led-placement.{ext}',dpi=180,bbox_inches='tight',facecolor='white')
plt.close(fig)
combined_pdf.close()
print('Three reference sheets and physical placement generated as SVG, PNG and PDF')
