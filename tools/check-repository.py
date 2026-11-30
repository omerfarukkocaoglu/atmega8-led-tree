"""Repository consistency checks; no compilation or hardware test is performed."""
from pathlib import Path
import hashlib,json,re,csv,collections
ROOT=Path(__file__).resolve().parents[1]
FIRMWARE=ROOT/'firmware/ATmega8A_CamAgaci_Final/ATmega8A_CamAgaci_Final.ino'
EXPECTED_FIRMWARE_SHA256='d5e719173c5e1608ef78cb72d639f6e512cfe12870a593323300fb76efedae1a'
checks=[]
def passed(name,detail):checks.append(dict(check=name,status='passed',detail=detail))
assert hashlib.sha256(FIRMWARE.read_bytes()).hexdigest()==EXPECTED_FIRMWARE_SHA256
passed('firmware_integrity','Byte-for-byte SHA-256 matches the supplied working sketch')
src=FIRMWARE.read_text(encoding='utf-8')
net=json.loads((ROOT/'hardware/netlist.json').read_text(encoding='utf-8'))
branches=list(csv.DictReader((ROOT/'hardware/led-matrix.csv').open(encoding='utf-8',newline='')))
assert len(branches)==30 and len({b['led'] for b in branches})==30
assert [int(b['ohms']) for b in branches].count(680)==5
assert [int(b['ohms']) for b in branches].count(1000)==25
expected_rows=[(11,'PD5'),(12,'PD6'),(13,'PD7'),(14,'PB0'),(15,'PB1')]
expected_cols=[(24,'PC1'),(25,'PC2'),(26,'PC3'),(3,'PD1'),(27,'PC4'),(28,'PC5')]
for i,b in enumerate(branches,1):
 r,c=divmod(i-1,6);assert b['led']==f'L{i}' and b['resistor']==f'R{i}'
 assert (int(b['row_pin']),b['row_port'])==expected_rows[r]
 assert (int(b['column_pin']),b['column_port'])==expected_cols[c]
 assert int(b['ohms'])==(680 if i in [4,8,16,20,28] else 1000)
 assert net['branches'][i-1]['led']==b['led']
passed('matrix_and_resistors','All 30 reference pairs, physical pins, columns and resistor values agree')
def array(name):
 m=re.search(r'const uint8_t '+name+r'\[5\] = \{([^}]+)\}',src)
 assert m;return [int(v.strip()) for v in m[1].split(',')]
assert array('rowD')==[32,64,128,0,0] and array('rowB')==[0,0,0,1,2]
assert 'const uint8_t columnC = 0x3e;' in src
assert 'if(col==3) d=0;' in src
assert '1<<(col<3 ? col+1 : col)' in src
assert '#define SLOW_INPUT PD3' in src and '#define FAST_INPUT PD4' in src
assert 'PIND&0x1c' in src and 'ADMUX=_BV(REFS0)' in src
assert 'UCSRB=0;' in src and 'F_CPU != 1000000UL' in src
passed('firmware_pin_review','Source register masks agree with final S/K/control/ADC pins; this is a source check, not execution')
masks=re.search(r'loveMasks\[3\].*?\{([^}]+)\}',src)[1]
masks=[int(v.strip().removesuffix('UL'),16) for v in masks.split(',')]
expected=[[2,3,4,8,12,17,18,19,20,21],[2,4,5,6,7,8,9,11,12,13,14,19],[2,4,6,7,8,10,15,16,22,25,26,27,28]]
assert [[i+1 for i in range(30) if v&(1<<i)] for v in masks]==expected
assert not masks[0]&(1<<15) and not masks[0]&(1<<21)
passed('glyph_masks','Z/Heart/Ö masks decoded; Z excludes L16 and L22')
frames=re.search(r'effectFrames\[3120\].*?\{(.*?)\};',src,re.S)[1]
assert len(re.findall(r'\d+',frames))==3120
passed('effect_table_size','3120 packed keyframe bytes, consistent with 48/64/48/48 frames')
broken=[];link_count=0
for p in ROOT.rglob('*.md'):
 for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
  if '://' in target or target.startswith(('#','mailto:')):continue
  target=target.split('#')[0]
  if not target:continue
  link_count+=1
  if not (p.parent/target).resolve().exists():broken.append((p.relative_to(ROOT).as_posix(),target))
assert not broken,broken
passed('relative_links',f'{link_count} local Markdown links/images resolve')
bad=[]
for p in ROOT.rglob('*'):
 if p.is_file() and p.suffix.lower() in ['.md','.json','.csv','.ino','.py','.step']:
  t=p.read_text(encoding='utf-8',errors='replace')
  if re.search(r'[A-Za-z]:[\\/]+Users[\\/]',t,re.I):bad.append(p.relative_to(ROOT).as_posix())
assert not bad,bad
passed('personal_paths','No personal Windows user paths found in readable publication text/STEP files')
forbidden=[p for p in ROOT.rglob('*') if p.suffix.lower() in ['.elf','.hex','.eep','.o','.map','.log']]
assert not forbidden,forbidden
passed('build_artifacts','No temporary firmware build products in the publication folder')
assert len([p for p in ROOT.rglob('*') if p.is_file() and p.stat().st_size>100_000_000])==0
passed('large_files','No file exceeds 100 MB in the publication folder')
colors=collections.Counter(b['color'] for b in branches)
assert colors==dict(red=8,green=8,yellow=7,blue=7)
passed('color_totals','8 red, 8 green, 7 blue, 7 yellow; consistent with reviewed front photo/layout')
inspection=json.loads((ROOT/'mechanical/inspection.json').read_text())
assert len(inspection)==2 and all(x['valid_brep'] and x['solids']==1 and x['stl_watertight'] for x in inspection)
passed('cad_record','Both STEP parts are valid single solids; derived STL meshes were checked watertight')
report=dict(scope='Repository/source checks only; no firmware compilation, electrical measurement or simulation',checks=checks)
(ROOT/'docs/repository-checks.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(report,indent=2))
