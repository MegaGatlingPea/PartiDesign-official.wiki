# Native CIF topology audit

Cases: 41; CIFs: 99; topology-passed CIFs: 99; topology-failed CIFs: 0; ligand budget deviations: 0.

Polymer lengths and fixed identities are strict assertions. Ligand design lengths specify a sampling heavy-atom budget; reconstruction can retain a connected subset. Requested and actual ligand counts are recorded separately. Fixed ligand graphs, attachment bonds, orders and omitted atoms remain strict. Distances are descriptive, with no quality cutoff.

| Assertion category | Passed | Failed |
| --- | ---: | ---: |
| authored_bond | 34 | 0 |
| authored_length | 82 | 0 |
| bond_records | 99 | 0 |
| ccd_identity | 4 | 0 |
| chain_count | 109 | 0 |
| coordinates | 99 | 0 |
| design_roles | 99 | 0 |
| fixed_identity | 260 | 0 |
| fixed_ligand_graph | 4 | 0 |
| ligand_attachment | 6 | 0 |
| ligand_graph | 18 | 0 |
| ligand_heavy_atoms | 22 | 0 |
| ligand_motif_atom | 30 | 0 |
| metadata | 99 | 0 |
| motif_atoms | 48 | 0 |
| motif_gap_length | 28 | 0 |
| motif_identity | 48 | 0 |
| motif_mapping | 20 | 0 |
| native_bond | 36 | 0 |
| native_fixed_identity | 308 | 0 |
| native_sequence | 91 | 0 |
| omitted_atom | 4 | 0 |
| structure | 198 | 0 |

| Case | CIFs | Topology passed | Topology failed | Budget deviations |
| --- | ---: | ---: | ---: | ---: |
| coa-pocket | 2 | 2 | 0 | 0 |
| dna-binding-protein | 10 | 10 | 0 | 0 |
| dna-known | 2 | 2 | 0 | 0 |
| glp1r-opt | 2 | 2 | 0 | 0 |
| glp1r-vhh | 2 | 2 | 0 | 0 |
| insr-binder | 2 | 2 | 0 | 0 |
| insr-dna | 2 | 2 | 0 | 0 |
| insr-fixed-complex | 2 | 2 | 0 | 0 |
| insr-rna | 2 | 2 | 0 | 0 |
| kras-growth | 2 | 2 | 0 | 0 |
| kras-hopping | 2 | 2 | 0 | 0 |
| kras-motif | 2 | 2 | 0 | 0 |
| kras-pocket | 2 | 2 | 0 | 0 |
| kras-pose-dock | 2 | 2 | 0 | 0 |
| kras-smiles-dock | 2 | 2 | 0 | 0 |
| kras-two-sites | 2 | 2 | 0 | 0 |
| larp1-rna-dock | 2 | 2 | 0 | 0 |
| mdm2-cyclic | 2 | 2 | 0 | 0 |
| mdm2-cyclotide | 2 | 2 | 0 | 0 |
| mdm2-disulfide | 2 | 2 | 0 | 0 |
| mdm2-isopeptide | 2 | 2 | 0 | 0 |
| mdm2-lactam | 2 | 2 | 0 | 0 |
| mdm2-linear | 2 | 2 | 0 | 0 |
| mdm2-mk8 | 2 | 2 | 0 | 0 |
| mdm2-multibridge | 2 | 2 | 0 | 0 |
| mdm2-whl | 2 | 2 | 0 | 0 |
| modified-peptide-motif | 2 | 2 | 0 | 0 |
| pdl1-cdr3 | 2 | 2 | 0 | 0 |
| pdl1-framework | 2 | 2 | 0 | 0 |
| pdl1-fv | 2 | 2 | 0 | 0 |
| pdz-peptide-dock | 2 | 2 | 0 | 0 |
| protein-backbone | 2 | 2 | 0 | 0 |
| protein-denovo | 2 | 2 | 0 | 0 |
| protein-motif | 2 | 2 | 0 | 0 |
| rna-backbone | 2 | 2 | 0 | 0 |
| rna-binding-protein | 10 | 10 | 0 | 0 |
| rna-denovo | 2 | 2 | 0 | 0 |
| rna-ethyl-maltol | 2 | 2 | 0 | 0 |
| rna-motif | 2 | 2 | 0 | 0 |
| rna-ss | 2 | 2 | 0 | 0 |
| tnfr1-scaffolds | 3 | 3 | 0 | 0 |

## Topology and identity failures

All recorded assertions passed.

## Ligand sampling budgets

| Case / CIF | Chain | Requested heavy-atom budget | Actual heavy atoms | Status |
| --- | --- | --- | ---: | --- |
| kras-growth / sample1_score_rank1.cif | L | [8] | 8 | matched |
| kras-growth / sample2_score_rank2.cif | L | [8] | 8 | matched |
| kras-motif / sample1_score_rank1.cif | L | [41] | 41 | matched |
| kras-motif / sample2_score_rank2.cif | L | [41] | 41 | matched |
| kras-pocket / sample2_score_rank1.cif | L | [24] | 24 | matched |
| kras-pocket / sample1_score_rank2.cif | L | [24] | 24 | matched |
| kras-two-sites / sample2_score_rank1.cif | L | [8] | 8 | matched |
| kras-two-sites / sample1_score_rank2.cif | L | [8] | 8 | matched |

## Explicit bond and attachment distances

| Case / CIF | Source | Endpoint 1 | Endpoint 2 | Order | Distance (Å) |
| --- | --- | --- | --- | --- | ---: |
| kras-growth / sample1_score_rank1.cif | ligand_attachment | L:.:C9 (auth A:303, id 1337) | L:.:X1 (auth L:303, id 1343) | single | 1.529906 |
| kras-growth / sample2_score_rank2.cif | ligand_attachment | L:.:C9 (auth A:303, id 1337) | L:.:X1 (auth L:303, id 1343) | single | 1.525194 |
| kras-pose-dock / sample2_score_rank1.cif | native_bond | A:26:SG (auth A:12, id 93) | L:.:C25 (auth A:303, id 1344) | single | 1.880602 |
| kras-pose-dock / sample1_score_rank2.cif | native_bond | A:26:SG (auth A:12, id 93) | L:.:C25 (auth A:303, id 1344) | single | 1.747308 |
| kras-two-sites / sample2_score_rank1.cif | ligand_attachment | L:.:C12 (auth A:303, id 1339) | L:.:X1 (auth L:303, id 1343) | single | 1.363248 |
| kras-two-sites / sample2_score_rank1.cif | ligand_attachment | L:.:C10 (auth A:303, id 1342) | L:.:X2 (auth L:303, id 1344) | single | 1.524852 |
| kras-two-sites / sample1_score_rank2.cif | ligand_attachment | L:.:C12 (auth A:303, id 1339) | L:.:X1 (auth L:303, id 1343) | single | 1.363771 |
| kras-two-sites / sample1_score_rank2.cif | ligand_attachment | L:.:C10 (auth A:303, id 1342) | L:.:X2 (auth L:303, id 1344) | single | 1.524021 |
| mdm2-cyclic / sample1_score_rank1.cif | authored_bond | P:1:N (auth P:1, id 682) | P:13:C (auth P:13, id 778) | single | 1.318542 |
| mdm2-cyclic / sample2_score_rank2.cif | authored_bond | P:1:N (auth P:1, id 682) | P:13:C (auth P:13, id 776) | single | 1.329653 |
| mdm2-cyclotide / sample1_score_rank1.cif | authored_bond | P:1:N (auth P:1, id 682) | P:34:C (auth P:34, id 937) | single | 1.328036 |
| mdm2-cyclotide / sample1_score_rank1.cif | authored_bond | P:4:SG (auth P:4, id 708) | P:26:SG (auth P:26, id 885) | single | 2.006954 |
| mdm2-cyclotide / sample1_score_rank1.cif | authored_bond | P:13:SG (auth P:13, id 785) | P:30:SG (auth P:30, id 917) | single | 2.037627 |
| mdm2-cyclotide / sample1_score_rank1.cif | authored_bond | P:20:SG (auth P:20, id 838) | P:32:SG (auth P:32, id 927) | single | 2.053660 |
| mdm2-cyclotide / sample2_score_rank2.cif | authored_bond | P:1:N (auth P:1, id 682) | P:34:C (auth P:34, id 930) | single | 1.333038 |
| mdm2-cyclotide / sample2_score_rank2.cif | authored_bond | P:4:SG (auth P:4, id 705) | P:26:SG (auth P:26, id 879) | single | 2.020621 |
| mdm2-cyclotide / sample2_score_rank2.cif | authored_bond | P:13:SG (auth P:13, id 785) | P:30:SG (auth P:30, id 908) | single | 2.037268 |
| mdm2-cyclotide / sample2_score_rank2.cif | authored_bond | P:20:SG (auth P:20, id 837) | P:32:SG (auth P:32, id 920) | single | 2.050425 |
| mdm2-disulfide / sample2_score_rank1.cif | authored_bond | P:2:SG (auth P:2, id 696) | P:14:SG (auth P:14, id 796) | single | 2.011159 |
| mdm2-disulfide / sample1_score_rank2.cif | authored_bond | P:2:SG (auth P:2, id 696) | P:14:SG (auth P:14, id 801) | single | 2.052415 |
| mdm2-isopeptide / sample2_score_rank1.cif | authored_bond | P:4:NZ (auth P:4, id 712) | P:8:CG (auth P:8, id 752) | single | 1.400546 |
| mdm2-isopeptide / sample1_score_rank2.cif | authored_bond | P:4:NZ (auth P:4, id 711) | P:8:CG (auth P:8, id 740) | single | 1.408098 |
| mdm2-lactam / sample2_score_rank1.cif | authored_bond | P:1:N (auth P:1, id 682) | P:9:CD (auth P:9, id 751) | single | 1.449109 |
| mdm2-lactam / sample1_score_rank2.cif | authored_bond | P:1:N (auth P:1, id 682) | P:9:CD (auth P:9, id 751) | single | 1.398145 |
| mdm2-mk8 / sample2_score_rank1.cif | authored_bond | P:4:CE (auth P:4, id 713) | P:8:CE (auth P:8, id 753) | double | 1.365255 |
| mdm2-mk8 / sample1_score_rank2.cif | authored_bond | P:4:CE (auth P:4, id 710) | P:8:CE (auth P:8, id 750) | double | 1.363709 |
| mdm2-multibridge / sample2_score_rank1.cif | authored_bond | P:1:N (auth P:1, id 706) | P:25:C (auth P:25, id 912) | single | 1.367196 |
| mdm2-multibridge / sample2_score_rank1.cif | authored_bond | P:2:SG (auth P:2, id 720) | P:6:SG (auth P:6, id 753) | single | 2.094280 |
| mdm2-multibridge / sample2_score_rank1.cif | authored_bond | P:10:CE (auth P:10, id 780) | P:14:CE (auth P:14, id 819) | single | 1.555250 |
| mdm2-multibridge / sample2_score_rank1.cif | authored_bond | P:19:SG (auth P:19, id 870) | W:.:CK (auth W:1, id 929) | single | 1.844743 |
| mdm2-multibridge / sample2_score_rank1.cif | authored_bond | P:23:SG (auth P:23, id 905) | W:.:CH (auth W:1, id 925) | single | 1.826061 |
| mdm2-multibridge / sample1_score_rank2.cif | authored_bond | P:1:N (auth P:1, id 706) | P:25:C (auth P:25, id 901) | single | 1.383778 |
| mdm2-multibridge / sample1_score_rank2.cif | authored_bond | P:2:SG (auth P:2, id 720) | P:6:SG (auth P:6, id 745) | single | 2.079582 |
| mdm2-multibridge / sample1_score_rank2.cif | authored_bond | P:10:CE (auth P:10, id 772) | P:14:CE (auth P:14, id 815) | single | 1.566933 |
| mdm2-multibridge / sample1_score_rank2.cif | authored_bond | P:19:SG (auth P:19, id 852) | W:.:CK (auth W:1, id 919) | single | 1.852251 |
| mdm2-multibridge / sample1_score_rank2.cif | authored_bond | P:23:SG (auth P:23, id 889) | W:.:CH (auth W:1, id 915) | single | 1.851215 |
| mdm2-whl / sample2_score_rank1.cif | authored_bond | P:4:SG (auth P:4, id 714) | W:.:CK (auth W:1, id 823) | single | 1.865392 |
| mdm2-whl / sample2_score_rank1.cif | authored_bond | P:11:SG (auth P:11, id 779) | W:.:CH (auth W:1, id 819) | single | 1.802472 |
| mdm2-whl / sample1_score_rank2.cif | authored_bond | P:4:SG (auth P:4, id 717) | W:.:CK (auth W:1, id 823) | single | 1.829472 |
| mdm2-whl / sample1_score_rank2.cif | authored_bond | P:11:SG (auth P:11, id 779) | W:.:CH (auth W:1, id 819) | single | 1.819686 |
| modified-peptide-motif / sample2_score_rank1.cif | authored_bond | P:4:CE (auth P:4, id 714) | P:8:CE (auth P:8, id 754) | double | 1.359130 |
| modified-peptide-motif / sample1_score_rank2.cif | authored_bond | P:4:CE (auth P:4, id 710) | P:8:CE (auth P:8, id 754) | double | 1.358150 |

The JSON report retains exact atom identities, CIF records, source hashes and every assertion. The CSV contains assertions and separate ligand-budget observation rows. Input YAML, CSV and CIF files are read only.

## Reproduce

Run from the cloned Wiki root in the PartiDesign environment:

```bash
python assets/tools/audit_topology.py \
  --expect-cases 41 --expect-files 99 \
  --json topology-audit.json --csv topology-audit.csv \
  --markdown topology-audit.md
```

Topology, identity or inventory errors return exit 1. Ligand-budget deviations retain exit 0.
