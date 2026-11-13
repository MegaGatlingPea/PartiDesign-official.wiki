"""Audit the deposited product graph and N1--GLU9:CD distance in every CIF."""
from pathlib import Path
import csv,json,math,sys
import gemmi

root=Path(sys.argv[1] if len(sys.argv)>1 else 'results')
rows=[]
for stage in ('raw','relaxed'):
 for path in sorted((root/stage).glob('lactam_*/*.cif')):
  block=gemmi.cif.read_file(str(path)).sole_block()
  atoms={}
  for r in block.find(['_atom_site.label_asym_id','_atom_site.label_seq_id','_atom_site.label_atom_id','_atom_site.Cartn_x','_atom_site.Cartn_y','_atom_site.Cartn_z']):
   key=(r[0],int(r[1]),r[2]);atoms[key]=tuple(float(r[i]) for i in (3,4,5))
  assert len({r for c,r,a in atoms if c=='P'})==15,path
  assert ('P',9,'OE2') not in atoms,path
  ends={('P',1,'N'),('P',9,'CD')};orders=[];backbone=set()
  for r in block.find(['_struct_conn.ptnr1_label_asym_id','_struct_conn.ptnr1_label_seq_id','_struct_conn.ptnr1_label_atom_id','_struct_conn.ptnr2_label_asym_id','_struct_conn.ptnr2_label_seq_id','_struct_conn.ptnr2_label_atom_id','_struct_conn.pdbx_value_order']):
   a=(r[0],int(r[1]),r[2]);b=(r[3],int(r[4]),r[5])
   if {a,b}==ends:orders.append(r[6])
   for x,y in ((a,b),(b,a)):
    if x[0]==y[0]=='P' and x[2]=='C' and y[2]=='N' and y[1]==x[1]+1:backbone.add((x,y))
  assert orders==['sing'],(path,orders)
  assert len(backbone)==14,(path,len(backbone))
  distance=math.dist(atoms[('P',1,'N')],atoms[('P',9,'CD')])
  assert math.isfinite(distance)
  rows.append({'stage':stage,'task':path.parent.name,'filename':path.name,'distance_A':distance,'peptide_residues':15,'sequential_bonds':14,'lactam_order':'single','OE2_present':False})
assert len(rows)==20,len(rows)
(root/'audit.json').write_text(json.dumps(rows,indent=2)+'\n')
with (root/'audit.csv').open('w') as f:
 writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
print('Audited 20 CIFs: 15 peptide residues, 14 sequential bonds, one lactam single bond, GLU9 OE2 absent.')
