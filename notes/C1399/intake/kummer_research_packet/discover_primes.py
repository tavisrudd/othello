#!/usr/bin/env python3
"""Replay the small-prime search on the exact midpoint resultants."""
import argparse
import json
from math import isqrt
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'results'


def primes_to(limit):
    sieve = bytearray(b'\x01')*(limit+1)
    sieve[:2] = b'\x00\x00'
    for p in range(2,isqrt(limit)+1):
        if sieve[p]:
            sieve[p*p:limit+1:p] = b'\x00'*((limit-p*p)//p+1)
    return [p for p in range(2,limit+1) if sieve[p]]


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--bound',type=int,default=500000)
    args=parser.parse_args()
    rows=json.loads((OUT/'exact_resultants.json').read_text())
    ps=primes_to(args.bound)
    previous=[]
    report=[]
    for row in rows:
        R=int(row['exact_resultant_hex'],16)
        factors=[]
        for p in ps:
            if R%p:
                continue
            v=0;z=R
            while z%p==0:
                z//=p;v+=1
            factors.append({'prime':p,'valuation':v,'fresh':all(r%p for r in previous)})
        report.append({'depth':row['depth'],'factors':factors})
        previous.append(R)
        print(row['depth'],[(x['prime'],x['valuation'],x['fresh']) for x in factors])
    if args.bound>=479533:
        assert {'prime':479533,'valuation':1,'fresh':True} in report[5]['factors']
    if args.bound>=7057:
        assert {'prime':7057,'valuation':1,'fresh':True} in report[2]['factors']
    (OUT/'prime_search.json').write_text(json.dumps({'bound':args.bound,'report':report},indent=2)+'\n')
    print('PASS prime search (candidate generation; ordinary checks are separate).')

if __name__=='__main__':
    main()
