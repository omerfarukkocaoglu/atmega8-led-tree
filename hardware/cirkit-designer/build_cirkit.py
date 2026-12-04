"""Build an import candidate using the actual led-resistor.ckt archive schema.

This is an offline authoring tool, not Cirkit Designer or a circuit simulator.
No application import/export success is implied by a successful local build.
Dependencies: Python 3, Pillow. Template artwork is not copied into the output.
"""
from __future__ import annotations

import argparse
import base64
import copy
import csv
import hashlib
import io
import json
import math
import re
from pathlib import Path
import sys
import uuid
import zipfile
from xml.sax.saxutils import escape

# Reuse dependencies installed for this repository, when running in this workspace.
DEP = Path(__file__).resolve().parents[1] / "deps"
if DEP.is_dir():
    sys.path.insert(0, str(DEP))
from PIL import Image, ImageDraw, ImageFont

SCALE = 3
INK = "#202a34"
MUTED = "#586575"
NS = uuid.UUID("74288afd-06da-4d4b-a216-6fad78dc13c7")
FONT = Path("C:/Windows/Fonts/arial.ttf")
BOLD = Path("C:/Windows/Fonts/arialbd.ttf")


def ident(s):
    return str(uuid.uuid5(NS, s))


class Art:
    def __init__(self, w, h, opaque=False):
        self.w, self.h = w, h
        self.im = Image.new("RGBA", (int(w * SCALE), int(h * SCALE)), "white" if opaque else (255, 255, 255, 0))
        self.d = ImageDraw.Draw(self.im)
        self.svg = []

    def line(self, points, fill=INK, width=2):
        self.d.line([(round(x*SCALE), round(y*SCALE)) for x, y in points], fill=fill, width=max(1, round(width*SCALE)), joint="curve")
        p = " ".join(f"{x:g},{y:g}" for x, y in points)
        self.svg.append(f'<polyline points="{p}" fill="none" stroke="{fill}" stroke-width="{width}"/>')

    def rect(self, box, outline=INK, fill=None, width=2):
        self.d.rectangle(tuple(round(v*SCALE) for v in box), fill=fill, outline=outline, width=max(1, round(width*SCALE)))
        x1,y1,x2,y2=box
        self.svg.append(f'<rect x="{x1:g}" y="{y1:g}" width="{x2-x1:g}" height="{y2-y1:g}" fill="{fill or "none"}" stroke="{outline or "none"}" stroke-width="{width}"/>')

    def circle(self, x, y, r, fill=None, outline=INK, width=2):
        self.d.ellipse(tuple(round(v*SCALE) for v in (x-r,y-r,x+r,y+r)), fill=fill, outline=outline, width=max(1, round(width*SCALE)))
        self.svg.append(f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{fill or "none"}" stroke="{outline or "none"}" stroke-width="{width}"/>')

    def polygon(self, points, fill=None, outline=INK, width=2):
        self.d.polygon([(round(x*SCALE),round(y*SCALE)) for x,y in points], fill=fill)
        self.line(points+[points[0]], fill=outline, width=width)
        self.svg.append(f'<polygon points="{" ".join(f"{x:g},{y:g}" for x,y in points)}" fill="{fill or "none"}" stroke="{outline}" stroke-width="{width}"/>')

    def text(self, x, y, text, size=16, fill=INK, anchor="left", bold=False):
        fpath = BOLD if bold else FONT
        if not fpath.exists():
            fpath = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
        font = ImageFont.truetype(str(fpath), round(size*SCALE))
        pilanchor={"left":"lt","right":"rt","center":"mt"}[anchor]
        self.d.text((round(x*SCALE),round(y*SCALE)),text,font=font,fill=fill,anchor=pilanchor)
        svga={"left":"start","right":"end","center":"middle"}[anchor]
        self.svg.append(f'<text x="{x:g}" y="{y+size*0.82:g}" font-family="Arial, DejaVu Sans, sans-serif" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{svga}" fill="{fill}">{escape(text)}</text>')

    def png(self):
        b=io.BytesIO(); self.im.save(b,format="PNG"); return b.getvalue()

    def vector(self):
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">' + "".join(self.svg) + "</svg>"

    def pin(self, x, y):
        self.circle(x,y,3,fill="white",outline=INK,width=1.4)


def prop(key, value, units="", numeric=False):
    return {"version":2,"id":key,"label":key,"description":"","units":units,
            "type":"decimal" if numeric else "string","value":str(value),"displayFormat":"input","showOnComp":False}


class Project:
    def __init__(self, template, netlist):
        self.template=Path(template)
        with zipfile.ZipFile(template) as z:
            self.core=json.loads(z.read("cirkitFile.json"))
            self.project=json.loads(z.read("project.json"))
            types=json.loads(z.read("jsons/user_defined.json"))
        self.core=copy.deepcopy(self.core)
        self.wired_template=copy.deepcopy(next(t for t in types["subtypes"] if t["pinInfo"]["pinType"]=="wired"))
        self.type_container={"type":types["type"],"version":types["version"],"subtypes":[]}
        self.parts={}; self.images={}; self.entries={}; self.bom=[]
        self.netlist=netlist
        self.pinpos={}; self.pinnet={}; self.edges=[]; self.routes=[]
        self.netcolors={"+5V":"#bf3038","GND":"#25313c","RESET":"#89489d","AREF":"#168486",
                        "POT_WIPER":"#9a651a","BUTTON":"#9a651a","SLOW":"#9a651a","FAST":"#9a651a"}
        self.netcolors.update({f"S{i}":"#23784b" for i in range(1,6)})
        self.netcolors.update({f"K{i}":"#2767a1" for i in range(1,7)})

    def add(self, ref, title, art, origin, pins, value, role, properties=()):
        cid=ident("instance:"+ref); tid=ident("type:"+ref)
        sid=ident("image:"+ref)+".png"; iid=ident("icon:"+ref)+".png"
        subtype=copy.deepcopy(self.wired_template)
        subtype.update({"subtypeName":title,"category":["User Defined"],"id":tid,"componentVersion":1,
                        "userDefined":True,"subtypeDescription":role+". Schematic-only custom symbol; no simulation model.",
                        "subtypePic":sid,"iconPic":iid,"hasComponentImageSvg":False,"componentImageSvgUrl":"",
                        "imageLocation":"local_cache","properties":[],"propertiesV2":list(properties)})
        pinlist=[]; circles=[]
        for n,(p,(x,y),label,net) in enumerate(pins):
            p=str(p)
            pinlist.append({"uniquePinIdString":p,"positionMil":f"{x/0.15:.8f},{(art.h-y)/0.15:.8f}",
                            "isAnchorPin":n==0,"label":label})
            pid=f"pin-type-component_{cid}_{p}"
            self.pinpos[pid]=[float(origin[0]+x),float(origin[1]+y)]
            self.pinnet[pid]=net
            circles.append(self.pinpos[pid])
        subtype["pinInfo"]={"numDisplayCols":f"{art.w/15:.8f}","numDisplayRows":f"{art.h/15:.8f}",
                            "pins":pinlist,"pinType":"wired"}
        inst={"compProperties":{p["id"]:copy.deepcopy(p) for p in properties},"position":[origin[0]+art.w/2,origin[1]+art.h/2],
              "typeId":tid,"componentVersion":1,"instanceId":cid,"orientation":"up","circleData":circles,
              "instanceLabelData":{"version":1,"text":ref,"visible":False,"offset":None},
              "componentAssets":[],"cirkitStudioVersion":self.core["componentsData"][0]["cirkitStudioVersion"]}
        self.parts[ref]={"instance":inst,"subtype":subtype,"art":art,"origin":origin,"value":value,"role":role}
        self.type_container["subtypes"].append(subtype)
        self.images["images/"+sid]=art.png()
        thumb=art.im.copy(); thumb.thumbnail((192,192))
        b=io.BytesIO(); thumb.save(b,format="PNG"); self.images["images/"+iid]=b.getvalue()
        self.entries["symbols/"+ref.replace(".","-")+".svg"]=art.vector().encode()
        self.bom.append([ref,title,value,role])

    def pin(self, ref, n):
        return f'pin-type-component_{self.parts[ref]["instance"]["instanceId"]}_{n}'

    def wire(self, a, b, mids=()):
        a=self.pin(*a); b=self.pin(*b)
        if self.pinnet[a] is None or self.pinnet[a]!=self.pinnet[b]:
            raise ValueError(f"Wrong wire {a} -> {b}")
        route=[self.pinpos[a]]+[list(p) for p in mids]+[self.pinpos[b]]
        route=[p for i,p in enumerate(route) if i==0 or p!=route[i-1]]
        if any(x1!=x2 and y1!=y2 for (x1,y1),(x2,y2) in zip(route,route[1:])):
            raise ValueError(f"Non-orthogonal route {route}")
        self.edges.append([a,b]); self.routes.append(route)

    def finish(self):
        nets={}
        for p,net in self.pinnet.items():
            if net is not None: nets.setdefault(net,[]).append(p)
        names=list(nets); uids={net:f"{i:016x}" for i,net in enumerate(names)}
        core=self.core
        core["pin_to_graph"]={p:[] for p in self.pinnet}
        for a,b in self.edges:
            core["pin_to_graph"][a].append(b); core["pin_to_graph"][b].append(a)
        core["pin_to_color"]={p:self.netcolors.get(net,"#6f7781") if net is not None else "#000000" for p,net in self.pinnet.items()}
        core["pin_to_state"]={p:"neutral" for p in self.pinnet}
        core["pin_to_uid"]={p:uids[net] if net is not None else "_" for p,net in self.pinnet.items()}
        core["uid_to_net"]={"_":[],**{uids[n]:pins for n,pins in nets.items()}}
        core["uid_to_text_label"]={uids[n]:n for n in names}
        core["next_color_idx"]=len(nets)
        core["wires_placed_in_order"]=copy.deepcopy(self.edges)
        core["wires_removed_and_placed_in_order"]=[[[],copy.deepcopy(self.edges)]]
        core["arduino_state"]="arduino_off"
        core["component_id_to_pins"]={p["instance"]["instanceId"]:[i["uniquePinIdString"] for i in p["subtype"]["pinInfo"]["pins"]] for p in self.parts.values()}
        core["componentsData"]=[p["instance"] for p in self.parts.values()]
        core["all_breadboard_info_list"]=[]; core["breadboard_info_list"]=[]; core["holeBoards"]=[]
        core["bounds"]={"top":"70","left":"30","width":"2930","height":"2470","x":"30","y":"70"}
        core["cachedBreadboardPrettyViewWires"]=[]
        for (a,b),path in zip(self.edges,self.routes):
            core["cachedBreadboardPrettyViewWires"].append(json.dumps({"color":core["pin_to_color"][a],"startPinId":a,"endPinId":b,
                "rawStartPinId":a,"rawEndPinId":b,"pointPath":json.dumps({"listOfPointStrings":[f"{x:.10f}_{y:.10f}" for x,y in path]},separators=(",",":"))},separators=(",",":")))
        core["projectDescription"]=("ATmega8 LED Tree Lamp — Ömer Faruk Kocaoğlu\n"
            "5 V USB Type-C, no battery/charger/UPS. Internal 1 MHz RC. Physical DIP-28 pin numbers, top view.\n"
            "S1–S5 = 11/PD5, 12/PD6, 13/PD7, 14/PB0, 15/PB1. K1–K6 = 24/PC1,25/PC2,26/PC3,3/PD1,27/PC4,28/PC5.\n"
            "30 individually resisted LEDs, 5 electrical rows × 6 columns; branch tiers are different.\n"
            "R4/R8/R16/R20/R28 = 680 Ω; all other LED resistors = 1 kΩ, including R12/R24.\n"
            "USB1.R1 = one 5.1 kΩ resistor fitted in the module; CC topology unknown, so its two pins are intentionally unwired.\n"
            "C1/C2/C3 = 100 nF; C4 = 47 µF/16 V polarized. AREF has C3 to GND only.\n"
            "SW2 ON-OFF-ON common=GND, slow=PD3, fast=PD4. Centre leaves both inputs open; MCU remains powered.\n"
            "Control pull-ups are internal. ISP 17/18/19 reserved, not wired to an invented connector. No UART.\n"
            "Custom symbols have no executable simulation models. No simulation or hardware measurement performed.\n"
            "This editable-format candidate was authored OFFLINE using the supplied actual .ckt export schema. APPLICATION IMPORT NOT YET VERIFIED.\n"
            "Original working firmware is unchanged. For direct ESP32 ISP use 3.3 V; disconnect ALL programmer wiring before applying lamp 5 V.\n"
            "Symbol pinout checked against Microchip DS40001974B Figure 1-1 and the supplied final firmware/netlist.")
        return core


def resistor(ref, value, row=None, horizontal=False, unknown=False):
    a=Art(174 if ref=="R_RESET" else 150,110)
    if horizontal:
        pins=[(0,(0,55),"internal pad 1 (net unverified)",None),(1,(150,55),"internal pad 2 (net unverified)",None)]
        a.line([(0,55),(48,55)]); a.rect((48,46,102,64),fill="white"); a.line([(102,55),(150,55)])
        a.text(75,3,ref,15,anchor="center",bold=True); a.text(75,77,value,15,anchor="center")
    else:
        pins=[(0,(48,0),"row / supply side",None),(1,(48,110),"LED anode / reset side",None)]
        a.line([(48,0),(48,32)]); a.rect((38,32,58,78),fill="white"); a.line([(48,78),(48,110)])
        a.text(72,35,ref,17,bold=True); a.text(72,61,value,16)
        if row: a.text(3,5,row,14,fill="#23784b",bold=True)
    for _,(x,y),_,_ in pins: a.pin(x,y)
    return a,pins


def build(template, netlist, out):
    p=Project(template,netlist)
    # U1 is the physical, top-view DIP-28 layout, not an Arduino board substitute.
    a=Art(650,920)
    a.rect((25,75,625,865),fill="#f8fafc")
    a.line([(325+17*math.cos(t),75+17*math.sin(t)) for t in [i*math.pi/24 for i in range(25)]],width=2)
    a.text(325,20,"U1  ATmega8A-PU · DIP-28",24,anchor="center",bold=True)
    a.text(325,885,"Physical pin numbers · top view",17,anchor="center",fill=MUTED)
    a.circle(43,94,3,fill=INK)
    a.text(325,440,"1 MHz RC",14,anchor="center",fill=MUTED)
    a.text(325,466,"No crystal",13,anchor="center",fill=MUTED)
    a.text(325,490,"No UART",13,anchor="center",fill=MUTED)
    pins=[]
    for item in netlist["pins"]:
        n=item["pin"]; left=n<=14; r=n-1 if left else 28-n; y=110+55*r; x=0 if left else 650
        net=item["net"]
        actualnet=None if net=="NC" or net.startswith("ISP_") else net
        label=f'{n}: {item["port"]}'
        pins.append((n,(x,y),label,actualnet))
        a.line([(x,y),(25 if left else 625,y)])
        a.text(45 if left else 605,y-20,f'{n}  {item["port"]}',18,anchor="left" if left else "right",bold=True)
        shown=net.replace("ISP_", "ISP ")+ (" (reserved)" if net.startswith("ISP_") else "")
        a.text(45 if left else 605,y+4,shown,14,anchor="left" if left else "right",fill=p.netcolors.get(net,MUTED))
        a.pin(x,y)
    p.add("U1","ATmega8A-PU (DIP-28)",a,(250,380),pins,"ATmega8A-PU", "Physical DIP-28 MCU, internal 1 MHz clock",[prop("Model","ATmega8A-PU"),prop("Clock",1000000,"Hz",True)])

    # Electrical matrix, one resistor and one LED per branch. Visual branch tiers are not rows.
    colxs=[1320+260*c for c in range(6)]
    rowys=[350+310*r for r in range(5)]
    ledcolors={"red":"#cf3543","green":"#258859","yellow":"#c79a00","blue":"#2773bc"}
    for b in netlist["branches"]:
        n=int(b["led"][1:]); r=(n-1)//6; c=(n-1)%6; cx=colxs[c]-70; y=rowys[r]
        val="680 Ω" if b["ohms"]==680 else "1 kΩ"
        a,pins=resistor(b["resistor"],val,b["row"] if c==0 else None)
        pins=[(0,pins[0][1],b["row"],b["row"]),(1,pins[1][1],b["led"]+" anode",b["led"]+"_A")]
        p.add(b["resistor"],f'{b["resistor"]} · {val}',a,(cx-48,y+15),pins,str(b["ohms"])+" Ω","Individual LED current limiting",[prop("Resistance",b["ohms"],"Ω",True)])
        a=Art(150,110); col=ledcolors[b["color"]]
        a.line([(48,0),(48,30)]); a.polygon([(31,30),(65,30),(48,61)],fill=col)
        a.line([(28,66),(68,66)],width=3); a.line([(48,66),(48,110)])
        for ox,oy in [(74,40),(82,55)]:
            a.line([(ox,oy),(ox+18,oy-19)],fill=col)
            a.line([(ox+9,oy-19),(ox+18,oy-19),(ox+18,oy-10)],fill=col)
        a.text(80,73,b["led"],18,bold=True); a.text(80,94,b["color"],13,fill=col)
        a.text(16,10,"A",11,fill=MUTED); a.text(16,87,"K",11,fill=MUTED)
        a.pin(48,0); a.pin(48,110)
        pins=[(0,(48,0),"Anode",b["led"]+"_A"),(1,(48,110),"Cathode",b["column"])]
        p.add(b["led"],b["led"]+" · "+b["color"]+" LED",a,(cx-48,y+140),pins,"3 mm / "+b["color"],"Fixed-colour LED",[prop("Color",b["color"]),prop("Diameter",3,"mm",True)])
        p.wire((b["resistor"],1),(b["led"],0))

    # Five row nets: distribute resistor input pins, then route to physical MCU pins.
    for r,source in enumerate([11,12,13,14,15]):
        refs=[f"R{r*6+c+1}" for c in range(6)]; y=rowys[r]
        first=p.pinpos[p.pin(refs[0],0)]; sp=p.pinpos[p.pin("U1",source)]
        if r<4:
            left=200-r*26; bottom=1880+r*26; right=1100+r*24
            mids=[(left,sp[1]),(left,bottom),(right,bottom),(right,y),(first[0],y)]
        else:
            mids=[(1196,sp[1]),(1196,y),(first[0],y)]
        p.wire(("U1",source),(refs[0],0),mids)
        for prev,nxt in zip(refs,refs[1:]):
            a=p.pinpos[p.pin(prev,0)]; b=p.pinpos[p.pin(nxt,0)]
            p.wire((prev,0),(nxt,0),[(a[0],y),(b[0],y)])

    # Six column nets. K4 deliberately uses physical pin 3/PD1.
    for c,source in enumerate([24,25,26,3,27,28]):
        refs=[f"L{r*6+c+1}" for r in range(5)]; x=colxs[c]; top=160+17*c
        sp=p.pinpos[p.pin("U1",source)]; dest=p.pinpos[p.pin(refs[0],1)]
        lane=958+c*20 if source!=3 else 76
        p.wire(("U1",source),(refs[0],1),[(lane,sp[1]),(lane,top),(x,top),(x,dest[1])])
        for prev,nxt in zip(refs,refs[1:]):
            a=p.pinpos[p.pin(prev,1)]; b=p.pinpos[p.pin(nxt,1)]
            p.wire((prev,1),(nxt,1),[(x,a[1]),(x,b[1])])

    # Type-C board is a black box: only VBUS and GND are verified.
    a=Art(360,210)
    a.rect((15,30,345,200),fill="#f8fafc")
    a.line([(100,0),(100,30)]); a.line([(260,0),(260,30)])
    a.text(85,7,"VBUS",14,anchor="right",fill=p.netcolors["+5V"]); a.text(275,7,"GND",14)
    a.text(180,43,"USB1 · Type-C 5 V input",19,anchor="center",bold=True)
    a.text(180,175,"Internal CC wiring unverified",15,anchor="center",fill=MUTED)
    a.pin(100,0); a.pin(260,0)
    p.add("USB1","USB Type-C input module",a,(30,2130),[(0,(100,0),"VBUS","+5V"),(1,(260,0),"GND","GND")],"5 V input module","Verified VBUS/GND boundary; internal CC wiring unknown")
    a,pins=resistor("USB1.R1","5.1 kΩ",horizontal=True,unknown=True)
    p.add("USB1.R1","USB1.R1 · module resistor",a,(135,2200),pins,"5.1 kΩ","Installed at module R1 footprint; both internal nets intentionally unassigned",[prop("Resistance",5100,"Ω",True)])

    a,pins=resistor("R_RESET","10 kΩ")
    p.add("R_RESET","RESET pull-up",a,(520,2160),[(0,pins[0][1],"+5V","+5V"),(1,pins[1][1],"RESET","RESET")],"10 kΩ","External RESET pull-up",[prop("Resistance",10000,"Ω",True)])
    for ref,x,positive,value in [("C1",790,"+5V","100 nF"),("C2",1030,"+5V","100 nF"),("C3",1270,"AREF","100 nF"),("C4",1510,"+5V","47 µF / 16 V")]:
        a=Art(210 if ref=="C4" else 170,150); a.line([(48,0),(48,59)]); a.line([(24,59),(72,59)],width=3)
        a.line([(24,72),(72,72)],width=3); a.line([(48,72),(48,150)])
        a.text(88,45,ref,19,bold=True); a.text(88,71,value,15)
        if ref=="C4": a.text(12,36,"+",21,bold=True); a.text(88,97,"polarized",13,fill=MUTED)
        if ref=="C3": a.text(88,97,"AREF only",14,fill=p.netcolors["AREF"])
        if ref in ("C1","C2"): a.text(88,97,"pins "+("7–8" if ref=="C1" else "20–22"),13,fill=MUTED)
        a.pin(48,0); a.pin(48,150)
        p.add(ref,ref+" · "+value,a,(x,2160),[(0,(48,0),"+" if ref=="C4" else positive,positive),(1,(48,150),"−" if ref=="C4" else "GND","GND")],value,"Polarized input bulk capacitor" if ref=="C4" else "AREF bypass" if ref=="C3" else "Supply decoupling",[prop("Capacitance",47 if ref=="C4" else .1,"µF",True)]+([prop("Voltage rating",16,"V",True)] if ref=="C4" else []))

    a=Art(210,180)
    a.line([(0,105),(40,105)]); a.rect((40,95,170,115),fill="white"); a.line([(170,105),(210,105)])
    a.line([(105,0),(105,77)]); a.line([(96,67),(105,77),(114,67)])
    a.text(12,13,"RV1",18,bold=True); a.text(12,39,"10 kΩ",17)
    a.text(105,139,"Brightness",17,anchor="center"); a.text(15,81,"+5V",12); a.text(172,81,"GND",12)
    for x,y in [(0,105),(105,0),(210,105)]: a.pin(x,y)
    p.add("RV1","10 kΩ brightness potentiometer",a,(1770,2160),[(0,(0,105),"+5V outer","+5V"),(1,(105,0),"Wiper / ADC0","POT_WIPER"),(2,(210,105),"GND outer","GND")],"10 kΩ","ADC0 brightness control",[prop("Resistance",10000,"Ω",True)])

    a=Art(210,180); a.line([(0,105),(65,105)]); a.line([(145,105),(210,105)])
    a.circle(65,105,4,fill="white"); a.circle(145,105,4,fill="white"); a.line([(65,105),(135,78)])
    a.line([(95,62),(95,77)]); a.line([(79,62),(111,62)])
    a.text(105,8,"SW1 · Mode",18,anchor="center",bold=True); a.text(105,139,"Momentary NO",15,anchor="center"); a.text(105,159,"Internal pull-up",13,anchor="center",fill=MUTED)
    a.pin(0,105); a.pin(210,105)
    p.add("SW1","Mode push button",a,(2090,2160),[(0,(0,105),"PD2 / button","BUTTON"),(1,(210,105),"GND","GND")],"Momentary NO","Mode input, software internal pull-up")

    a=Art(280,200); a.line([(0,60),(80,60)]); a.line([(200,60),(280,60)])
    a.circle(80,60,4,fill="white"); a.circle(200,60,4,fill="white")
    a.line([(140,200),(140,131)]); a.circle(140,131,4,fill="white"); a.line([(140,131),(140,71)])
    a.text(140,7,"SW2 · ON-OFF-ON",18,anchor="center",bold=True)
    a.text(5,37,"Slow / PD3",14); a.text(275,37,"Fast / PD4",14,anchor="right")
    a.text(140,153,"Centre: both open",14,anchor="center"); a.text(161,181,"GND common",13,fill=MUTED)
    for x,y in [(140,200),(0,60),(280,60)]: a.pin(x,y)
    p.add("SW2","Speed toggle ON-OFF-ON",a,(2450,2150),[(0,(140,200),"Common / GND","GND"),(1,(0,60),"Slow / PD3","SLOW"),(2,(280,60),"Fast / PD4","FAST")],"ON-OFF-ON","Slow / LEDs off / fast; MCU stays powered")

    # Power distribution: chain actual component terminals on shared rails.
    plus=[("USB1",0),("R_RESET",0),("C1",0),("C2",0),("C4",0),("RV1",0)]
    for ap,bp in zip(plus,plus[1:]):
        aa=p.pinpos[p.pin(*ap)]; bb=p.pinpos[p.pin(*bp)]
        p.wire(ap,bp,[(aa[0],2050),(bb[0],2050)])
    for n,lane in [(7,145),(20,938)]:
        sp=p.pinpos[p.pin("U1",n)]; pp=p.pinpos[p.pin("C1",0)]
        p.wire(("U1",n),("C1",0),[(lane,sp[1]),(lane,2050),(pp[0],2050)])
    minus=[("USB1",1),("C1",1),("C2",1),("C3",1),("C4",1),("RV1",2),("SW1",1),("SW2",0)]
    for ap,bp in zip(minus,minus[1:]):
        aa=p.pinpos[p.pin(*ap)]; bb=p.pinpos[p.pin(*bp)]
        p.wire(ap,bp,[(aa[0],2430),(bb[0],2430)])
    for n,lane in [(8,125),(22,918)]:
        sp=p.pinpos[p.pin("U1",n)]; pp=p.pinpos[p.pin("C2",1)]
        p.wire(("U1",n),("C2",1),[(lane,sp[1]),(lane,2430),(pp[0],2430)])
    sp=p.pinpos[p.pin("U1",1)]; pp=p.pinpos[p.pin("R_RESET",1)]
    p.wire(("U1",1),("R_RESET",1),[(48,sp[1]),(48,2500),(pp[0],2500)])
    for n,ref,pinidx,lane,track in [(21,"C3",0,1090,1990),(23,"RV1",1,1070,2010),(4,"SW1",0,106,1970),(5,"SW2",1,90,1950),(6,"SW2",2,60,1930)]:
        sp=p.pinpos[p.pin("U1",n)]; pp=p.pinpos[p.pin(ref,pinidx)]
        p.wire(("U1",n),(ref,pinidx),[(lane,sp[1]),(lane,track),(pp[0],track)])
    p.finish()
    return p


def validate(p, destination, expected_firmware, firmware):
    c=p.core; checks=[]
    def check(name, ok):
        if not ok: raise AssertionError(name)
        checks.append(name)
    check("Observed native core version retained",c["raven_core_version"]==15)
    check("All 71 independently editable parts present",len(p.parts)==71)
    check("Unique component and type IDs",len({x["instance"]["instanceId"] for x in p.parts.values()})==71 and len({x["subtype"]["id"] for x in p.parts.values()})==71)
    check("Exactly 30 LED/resistor branches",all(f"L{i}" in p.parts and f"R{i}" in p.parts for i in range(1,31)))
    check("Correct 680-ohm set",{i for i in range(1,31) if p.parts[f"R{i}"]["instance"]["compProperties"]["Resistance"]["value"]=="680"}=={4,8,16,20,28})
    check("Other 25 resistors are 1 kohm",sum(p.parts[f"R{i}"]["value"]=="1000 Ω" for i in range(1,31))==25)
    source_ports={1:"PC6",2:"PD0",3:"PD1",4:"PD2",5:"PD3",6:"PD4",7:"VCC",8:"GND",9:"PB6",10:"PB7",11:"PD5",12:"PD6",13:"PD7",14:"PB0",15:"PB1",16:"PB2",17:"PB3",18:"PB4",19:"PB5",20:"AVCC",21:"AREF",22:"GND",23:"PC0",24:"PC1",25:"PC2",26:"PC3",27:"PC4",28:"PC5"}
    check("All 28 pins match Microchip DS40001974B Figure 1-1",all(source_ports[i["pin"]]==i["port"].split(" / ")[0] for i in p.netlist["pins"]))
    check("DIP-28 top-view pin numbering",[i["uniquePinIdString"] for i in p.parts["U1"]["subtype"]["pinInfo"]["pins"]]==[str(i) for i in range(1,29)])
    roots={x:x for x in c["pin_to_graph"]}
    def find(x):
        while roots[x]!=x:
            roots[x]=roots[roots[x]]; x=roots[x]
        return x
    for aa,bb in p.edges:
        checkroot=find(aa); roots[checkroot]=find(bb)
        assert aa in c["pin_to_graph"][bb] and bb in c["pin_to_graph"][aa]
        assert c["pin_to_uid"][aa]==c["pin_to_uid"][bb]
    for uid,pins in c["uid_to_net"].items():
        if uid!="_": assert len({find(x) for x in pins})==1
    check("Wire graph is symmetric, complete per net and has no inter-net shorts",True)
    rows=[11,12,13,14,15]; cols=[24,25,26,3,27,28]
    def same(a,b): return find(p.pin(*a))==find(p.pin(*b))
    for i in range(1,31):
        r=(i-1)//6; co=(i-1)%6
        assert same(("U1",rows[r]),(f"R{i}",0))
        assert same((f"R{i}",1),(f"L{i}",0))
        assert same((f"L{i}",1),("U1",cols[co]))
        assert not same((f"R{i}",0),(f"R{i}",1))
        assert not same((f"L{i}",0),(f"L{i}",1))
    check("Every S-row -> own resistor -> LED anode / cathode -> K-column verified",True)
    check("AREF bypass is isolated from +5V",same(("U1",21),("C3",0)) and same(("C3",1),("U1",22)) and not same(("U1",21),("U1",7)))
    check("VCC/AVCC and both GND pins wired",same(("U1",7),("U1",20)) and same(("U1",8),("U1",22)) and not same(("U1",7),("U1",8)))
    check("Reset pull-up correct",same(("U1",1),("R_RESET",1)) and same(("R_RESET",0),("USB1",0)))
    check("Potentiometer and button correct",same(("RV1",0),("USB1",0)) and same(("RV1",2),("USB1",1)) and same(("RV1",1),("U1",23)) and same(("SW1",0),("U1",4)) and same(("SW1",1),("U1",8)))
    check("ON-OFF-ON common and contacts correct",same(("SW2",0),("U1",8)) and same(("SW2",1),("U1",5)) and same(("SW2",2),("U1",6)))
    check("No invented CC1/CC2 resistor wiring",all(p.pinnet[p.pin("USB1.R1",i)] is None for i in (0,1)))
    check("Unused and reserved ISP pins remain unconnected",all(not c["pin_to_graph"][p.pin("U1",i)] for i in (2,9,10,16,17,18,19)))
    for part in p.parts.values():
        info=part["subtype"]["pinInfo"]; inst=part["instance"]; x0,y0=part["origin"]; hh=float(info["numDisplayRows"])*15
        for pin,point in zip(info["pins"],inst["circleData"]):
            xx,yy=map(float,pin["positionMil"].split(","))
            assert abs(x0+xx*.15-point[0])<1e-5 and abs(y0+hh-yy*.15-point[1])<1e-5
    check("Image pin coordinates map to native canvas coordinates",True)
    for pair,route,cache in zip(p.edges,p.routes,c["cachedBreadboardPrettyViewWires"]):
        assert route[0]==p.pinpos[pair[0]] and route[-1]==p.pinpos[pair[1]]
        cached=json.loads(cache); pointpath=json.loads(cached["pointPath"])
        assert len(pointpath["listOfPointStrings"])==len(route)
    check("Cached editable wire paths agree with graph endpoints",True)
    check("Working firmware byte-identical",hashlib.sha256(firmware.read_bytes()).hexdigest()==expected_firmware)
    source=firmware.read_text(encoding="utf-8")
    rd=[int(v) for v in re.search(r"rowD\[5\]\s*=\s*\{([^}]+)\}",source).group(1).split(",")]
    rb=[int(v) for v in re.search(r"rowB\[5\]\s*=\s*\{([^}]+)\}",source).group(1).split(",")]
    check("Firmware row register masks agree with S1-S5",rd==[32,64,128,0,0] and rb==[0,0,0,1,2])
    check("Firmware column register logic agrees with K1-K6",bool(re.search(r"columnC\s*=\s*0x3e",source)) and "if(col==3) d=0;" in source and "(col<3 ? col+1 : col)" in source and "d=_BV(PD1)" in source and "UCSRB=0;" in source)
    with zipfile.ZipFile(destination) as z:
        check("ZIP integrity",z.testzip() is None)
        for part in p.parts.values():
            for field in ("subtypePic","iconPic"):
                name="images/"+part["subtype"][field]; assert name in z.namelist()
                im=Image.open(io.BytesIO(z.read(name))); im.verify()
        check("All local component/icon images resolve and decode",True)
        check("Archive core roundtrip",json.loads(z.read("cirkitFile.json"))==c)
    check("49 separate electrical nets",len(c["uid_to_text_label"])==49)
    return {"status":"local-structural-checks-passed; application-import-unverified", "application_import_verified":False,
            "saved_cirkit_project_url":None,"simulation_run":False,"component_instances":len(p.parts),"leds":30,
            "led_series_resistors":30,"other_resistors":2,"electrical_nets":49,"wires":len(p.edges),
            "intentionally_unconnected_pins":9,"checks_passed":checks,
            "firmware_sha256":expected_firmware,"source_template_sha256":hashlib.sha256(p.template.read_bytes()).hexdigest(),
            "source_template_size":p.template.stat().st_size,"output_sha256":hashlib.sha256(destination.read_bytes()).hexdigest(),
            "manufacturer_pinout":"https://www.microchip.com/content/dam/mchp/documents/MCU08/ProductDocuments/DataSheets/ATmega8A-Data-Sheet-DS40001974B.pdf#page=9"}


def render(p,out):
    a=Art(3000,2590,opaque=True)
    a.text(50,35,"ATmega8 LED Tree Lamp",32,bold=True)
    a.text(50,83,"Offline preview of editable .ckt candidate · application import not yet verified",20,fill=MUTED)
    a.text(50,120,"5 V Type-C · 30 LEDs · individual resistors · no battery or external LED driver",18,fill=MUTED)
    for pair,path in zip(p.edges,p.routes):
        a.line(path,fill=p.core["pin_to_color"][pair[0]],width=2.1)
    # Dot only declared pin endpoints. Crossing wires do not create connections.
    for part in p.parts.values():
        x,y=part["origin"]; image=part["art"].im
        a.im.alpha_composite(image,(int(x*SCALE),int(y*SCALE)))
        asset="data:image/png;base64,"+base64.b64encode(part["art"].png()).decode()
        a.svg.append(f'<image href="{asset}" x="{x}" y="{y}" width="{part["art"].w}" height="{part["art"].h}"/>')
    for c in range(6):
        x=1320+260*c; a.text(x+8,270,f"K{c+1}",18,fill="#2767a1",bold=True)
        a.text(x+8,295,f"pin {[24,25,26,3,27,28][c]}",13,fill=MUTED)
    a.text(280,1410,"Circuit notes",24,bold=True)
    notes=["Electrical 5 × 6 matrix; tree branch tiers differ.",
           "R4, R8, R16, R20, R28: 680 Ω.","Other 25 LED resistors: 1 kΩ, including R12 / R24.",
           "AREF connects to C3 and GND, not directly to +5V.",
           "USB1.R1 is fitted; its internal CC nets are unverified.",
           "Toggle centre: LEDs off; MCU supply remains on.",
           "Control pull-ups are internal. ISP pins are reserved.",
           "Wire crossings do not create junctions.",
           "Direct ESP32 ISP: 3.3 V; disconnect all programmer",
           "wiring before powering the lamp from 5 V Type-C."]
    for i,note in enumerate(notes): a.text(280,1462+35*i,note,18,fill=MUTED)
    a.text(50,2540,"Schematic-only custom parts · no simulation performed · firmware unchanged · USB module CC topology intentionally unassigned",18,fill=MUTED)
    a.im.convert("RGB").save(out/"circuit-draft-overview.png")
    (out/"circuit-draft-overview.svg").write_text(a.vector(),encoding="utf-8")
    for name,box in [("matrix-draft-closeup.png",(1190,260,2900,1980)),("mcu-draft-closeup.png",(220,360,930,1320)),("power-controls-draft-closeup.png",(25,2110,2760,2370))]:
        a.im.crop(tuple(int(v*SCALE) for v in box)).convert("RGB").save(out/name)
    # Small review copy; the deliverable remains full resolution.
    a.im.resize((1500,1295),Image.Resampling.LANCZOS).convert("RGB").save(out/"overview-review.png")


def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--template",type=Path,required=True); ap.add_argument("--repository",type=Path,required=True); ap.add_argument("--output",type=Path,required=True); args=ap.parse_args()
    out=args.output; out.mkdir(parents=True,exist_ok=True)
    data=json.loads((args.repository/"hardware/netlist.json").read_text(encoding="utf-8"))
    firmware=args.repository/"firmware/ATmega8A_CamAgaci_Final/ATmega8A_CamAgaci_Final.ino"
    expected="d5e719173c5e1608ef78cb72d639f6e512cfe12870a593323300fb76efedae1a"
    p=build(args.template,data,out)
    target=out/"atmega8-led-tree-draft.ckt"
    entries={"cirkitFile.json":json.dumps(p.core,ensure_ascii=False,separators=(",",":")).encode(),
             "project.json":json.dumps(p.project,separators=(",",":")).encode(),
             "jsons/user_defined.json":json.dumps(p.type_container,ensure_ascii=False,separators=(",",":")).encode(),**p.images}
    with zipfile.ZipFile(target,"w",compression=zipfile.ZIP_STORED) as z:
        for name,content in entries.items():
            info=zipfile.ZipInfo(name,date_time=(2026,12,4,0,0,0)); z.writestr(info,content)
    report=validate(p,target,expected,firmware)
    (out/"validation.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    (out/"connection-audit.json").write_text(json.dumps({"pins":[{"pin_id":pin,"net":p.pinnet[pin],"xy":p.pinpos[pin]} for pin in p.pinnet],"wire_pairs":p.edges},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    with (out/"component-index.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f);w.writerow(["Reference","Component","Value / model","Role"]);w.writerows(p.bom)
    render(p,out)
    assets=out/"symbol-sources"; assets.mkdir(exist_ok=True)
    for name,content in p.entries.items(): (assets/Path(name).name).write_bytes(content)
    print(json.dumps({"output":str(target.resolve()),"bytes":target.stat().st_size,"component_instances":report["component_instances"],"wires":report["wires"],"nets":49,"checks":len(report["checks_passed"]),"application_import_verified":False},ensure_ascii=False))


if __name__=="__main__": main()
