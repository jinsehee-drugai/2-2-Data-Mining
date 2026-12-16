"""Screen all INCB rows against observed GSE92742 compound signature records.

Run from any directory with Python and openpyxl:
python screen_lincs.py --cache PATH_TO_SCRATCH_DIRECTORY
"""
import argparse
import csv
import gzip
from collections import defaultdict
from pathlib import Path
from urllib.request import urlopen

from openpyxl import load_workbook

parser = argparse.ArgumentParser()
parser.add_argument('--cache', type=Path, required=True)
parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
args = parser.parse_args()
args.cache.mkdir(exist_ok=True, parents=True)
def records(kind):
    name = f'GSE92742_Broad_LINCS_{kind}_info.txt.gz'
    path = args.cache / name
    if not path.exists():
        with urlopen('https://ftp.ncbi.nlm.nih.gov/geo/series/GSE92nnn/GSE92742/suppl/' + name, timeout=120) as source:
            path.write_bytes(source.read())
    with gzip.open(path, 'rt', encoding='utf-8') as stream:
        yield from csv.DictReader(stream, delimiter='\t')

def csv_file(path, header, rows):
    with path.open('w', encoding='utf-8-sig', newline='') as output:
        writer = csv.writer(output)
        writer.writerow(header)
        writer.writerows(rows)

cells = {r['cell_id']:r for r in records('cell')}
drugs = [r for r in records('pert') if r['pert_type']=='trt_cp']
book = load_workbook(next((args.root/'공지사항').glob('INCB*.xlsx')), read_only=True, data_only=True)
results = []
selected = set()
for sheet in book.worksheets[:2]:
    for i,r in enumerate(list(sheet.values)[1:],2):
        hits = {}
        for d in drugs:
            key = str(r[11] or '').strip()
            if key and key == d['inchi_key']:
                hits[d['pert_id']] = 'InChIKey'
            elif r[13] and str(r[13]) == d['pubchem_cid']:
                hits[d['pert_id']] = 'CID; verify structure'
            elif d['pert_iname'].casefold() == str(r[2]).strip().casefold():
                hits[d['pert_id']] = 'name only; verify structure'
        selected.update(hits)
        results.append((sheet.title,i,r,hits))

signatures = defaultdict(list)
for s in records('sig'):
    if s['pert_type']=='trt_cp' and s['pert_id'] in selected:
        signatures[s['pert_id']].append(s)

folder=args.root/'data'/'A_screen'
table=[]
for sheet,i,r,hits in results:
    ss=[s for pid in hits for s in signatures[pid]]
    table.append([sheet,i,r[0],r[2],r[13],r[17],'; '.join(sorted(set(hits.values()))),len(ss),
                  '; '.join(sorted({s['cell_id'] for s in ss})), '; '.join(sorted(hits)),
                  'record found; check structure, tissue and endpoint' if ss else 'no record found by these rules in GSE92742'])
csv_file(folder/'INCB_LINCS_scope.csv',['sheet','row','IDS','name','CID','identity_note','match_route','n_sig_records','cell_ids','pert_ids','interpretation'],table)
fields=['sig_id','pert_id','pert_iname','cell_id','pert_dose','pert_dose_unit','pert_time','pert_time_unit','distil_id']
csv_file(folder/'LINCS_matching_signatures.csv',fields+['primary_site','subtype'],([s[k] for k in fields]+[cells.get(s['cell_id'],{}).get(k,'') for k in ['primary_site','subtype']] for group in signatures.values() for s in group))
assert len(table)==373
print('matched rows',sum(r[7]>0 for r in table))
print('unique mapped workbook CIDs with records',len({r[4] for r in table if r[7] and r[4]}))
print('signature rows',sum(map(len,signatures.values())))
for r in table:
    if r[7]:print(r[3],r[6],r[7],r[8][:85])
