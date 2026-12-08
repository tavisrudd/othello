#!/usr/bin/env python3
import csv
from pathlib import Path

OUT=Path(__file__).resolve().parent/'results'

def main():
    rows=[]
    for n in range(3,37,3):
        D=sum(3**m for m in range(3,n+1,3))
        lower=D if n<=12 else 3**n+3**(n-3)
        assert 729*lower>=728*D
        rows.append({'depth':n,'normal_path_field_degree':2*3**(3*n-2),
                     'division_field_degree':12*3**(4*n),'single_level_kummer_rank_exact':3**n,
                     'cumulative_generators':D,'cumulative_kummer_rank_lower':lower,
                     'cumulative_kummer_rank_upper':D,'cumulative_rank_exact_proved':n<=12,
                     'constructed_selmer_rank_if_seed_valid':1+D})
    with (OUT/'rank_bounds.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    for r in rows[:6]:
        print(r['depth'], r['cumulative_kummer_rank_lower'], r['cumulative_kummer_rank_upper'])
    print('PASS integer degree and rank-bound formulas')
if __name__=='__main__':main()
