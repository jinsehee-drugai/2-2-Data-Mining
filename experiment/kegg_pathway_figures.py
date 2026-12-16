"""Annotate authentic KEGG map crops using saved KGML coordinates. Offline by default.
--build writes new supplemental exhibits; default verifies inputs and derived tables.
No original report, scientific fit or authoring block is changed.
"""
from pathlib import Path
import argparse, csv, hashlib, io, json, textwrap
import xml.etree.ElementTree as ET
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'data/kegg_map_review'; O=ROOT/'experiment/kegg_map_review'
GENES={'OPRM1':'4988','OGFR':'11054','VGF':'7425','CHRNB2':'1141','ADRA2C':'152','GNB2':'2783','GRK2':'156','GRK6':'2870'}
ROLES={'OPRM1':'Mu-opioid receptor; map label MOR/OPR', 'OGFR':'Opioid growth factor receptor; shares OPR category box, not interchangeable with MOR', 'VGF':'Neuropeptide precursor; VGF/TLQP-21 ligand-side branch', 'CHRNB2':'Neuronal nicotinic acetylcholine receptor beta subunit; grouped CHRN box', 'ADRA2C':'Alpha-2C adrenergic GPCR; grouped ADR box', 'GNB2':'G-protein beta subunit; included in grouped Gi/o map entries', 'GRK2':'GPCR kinase; included in grouped GRK box', 'GRK6':'GPCR kinase; included in grouped GRK box'}
def records():
    manifest=json.loads((D/'sources.json').read_text())
    for name,rec in manifest['files'].items():
        assert hashlib.sha256((D/name).read_bytes()).hexdigest()==rec['sha256'],name
    trees={p:ET.parse(D/(p+'.xml')).getroot() for p in ['hsa05032','hsa04080']}
    rows=[]
    for p,tree in trees.items():
        for gene,gid in GENES.items():
            ents=[e for e in tree.findall('entry') if 'hsa:'+gid in e.get('name','').split()]
            for e in ents or [None]:
                g=e.find('graphics') if e is not None else None
                rows.append({'pathway':p,'gene':gene,'kegg_gene':'hsa:'+gid,'present':int(e is not None),'entry':e.get('id') if e is not None else '', 'members':e.get('name') if e is not None else '', 'x':g.get('x') if g is not None else '', 'y':g.get('y') if g is not None else '', 'role':ROLES[gene]})
    present=lambda p:{r['gene'] for r in rows if r['pathway']==p and r['present']}
    assert present('hsa05032')=={'OPRM1','GNB2','GRK2','GRK6'}
    assert present('hsa04080')=={'OPRM1','OGFR','VGF','CHRNB2','ADRA2C'}
    # Check exact grouped-map relationships; do not expand into individual experimental edges.
    rel={(e.get('entry1'),e.get('entry2')):{s.get('name') for s in e.findall('subtype')} for e in trees['hsa05032'].findall('relation')}
    assert rel[('379','95')]=={'activation','phosphorylation'}
    assert rel[('95','280')]=={'activation'}
    assert rel[('78','167')]=={'activation'}
    old=list(csv.DictReader((ROOT/'experiment/context_extension/kegg_membership.csv').open(encoding='utf-8')))
    for r in old:
        if r['gene'] in GENES:
            actual={x['entry'] for x in rows if x['pathway']==r['pathway'] and x['gene']==r['gene'] and x['present']}
            assert actual==set(filter(None,r['entry_ids'].split(';'))),(r,actual)
    return rows,trees

def csvtext(rows):
    s=io.StringIO();w=csv.DictWriter(s,fieldnames=rows[0].keys(),lineterminator='\n');w.writeheader();w.writerows(rows);return s.getvalue()

def crop(ax,tree,p,bounds,entries):
    x0,y0,x1,y1=bounds
    im=Image.open(D/(p+'.png'))
    ax.imshow(im.crop(bounds),extent=(x0,x1,y1,y0))
    byid={e.get('id'):e for e in tree.findall('entry')}
    for eid,color in entries:
        g=byid[eid].find('graphics');x,y,w,h=[float(g.get(a)) for a in ('x','y','width','height')]
        assert x0<x<x1 and y0<y<y1
        ax.add_patch(Rectangle((x-w/2-3,y-h/2-3),w+6,h+6,fill=False,edgecolor=color,lw=2.2))
    ax.set_xlim(x0,x1);ax.set_ylim(y1,y0);ax.axis('off')

def build(trees):
    O.mkdir(exist_ok=True)
    plt.rcParams.update({'font.family':'DejaVu Sans','savefig.dpi':200})
    fig,ax=plt.subplots(figsize=(12,7))
    fig.subplots_adjust(left=.015,right=.985,top=.98,bottom=.12)
    crop(ax,trees['hsa05032'],'hsa05032',(70,780,855,1175),[('95','#C53B3E'),('280','#087F8C'),('379','#087F8C')])
    fig.text(.5,.065,'MOR: OPRM1     |     Gi/o group: includes GNB2     |     GRK group: includes GRK2 / GRK6',ha='center',fontsize=11)
    fig.text(.5,.02,'KEGG hsa05032 (detail) | Map: © Kanehisa Laboratories',ha='center',fontsize=9,color='#555555')
    fig.savefig(O/'kegg_oprm1_context.png');fig.savefig(O/'kegg_oprm1_context.pdf');plt.close(fig)
    fig,axes=plt.subplots(2,2,figsize=(10,6.5))
    fig.subplots_adjust(left=.04,right=.96,top=.92,bottom=.09,wspace=.18,hspace=.35)
    panels=[('A  OPR group: includes OPRM1 / OGFR',(250,630,455,705),'125'),('B  ADR group: includes ADRA2C',(40,190,255,245),'143'),('C  VGF',(40,772,255,825),'312'),('D  CHRN group: includes CHRNB2',(1085,210,1280,294),'242')]
    for ax,(title,bounds,eid) in zip(axes.flat,panels):
        crop(ax,trees['hsa04080'],'hsa04080',bounds,[(eid,'#C53B3E' if eid=='125' else '#087F8C')]);ax.set_title(title,fontsize=11,pad=10)
    fig.text(.5,.02,'KEGG hsa04080 (separate details) | Map: © Kanehisa Laboratories',ha='center',fontsize=9,color='#555555')
    fig.savefig(O/'kegg_receptor_branches.png');fig.savefig(O/'kegg_receptor_branches.pdf');plt.close(fig)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--build',action='store_true');args=parser.parse_args()
    rows,trees=records();expected=csvtext(rows)
    if args.build:
        build(trees);(O/'locations.csv').write_text(expected,encoding='utf-8')
        hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in O.iterdir() if p.suffix in ['.png','.pdf','.csv']}
        (O/'artifact_hashes.json').write_text(json.dumps(hashes,indent=2),encoding='utf-8')
    else:
        assert (O/'locations.csv').read_text(encoding='utf-8')==expected
        for name,h in json.loads((O/'artifact_hashes.json').read_text()).items():assert hashlib.sha256((O/name).read_bytes()).hexdigest()==h,name
    print('PASS: saved KEGG image/KGML hashes, eight-gene mapping, original membership, three grouped relations and supplemental outputs checked.')
    print('No statistical model rerun; no pathway activation or drug-pair effect tested. Visual review is separate.')
