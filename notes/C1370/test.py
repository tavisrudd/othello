"""Registered BST interval comparison, after absolute frames are complete.

Replay from repository root (stdout is the canonical JSON certificate):
uv run -q --with python-flint==0.9.0 python notes/C1370/test.py notes/C1370/t6

Trusts the input certificates, C1354's pairing/frame conventions, and Arb's
outward logarithms. PARI containment checks a numerical decimal, not a
second certified derivative. Exact rational endpoints certify the final
bounded candidate test; the separation argument proves completeness.
"""
import argparse
from fractions import Fraction as F
from math import ceil, floor, isqrt
from pathlib import Path
import hashlib
import json
import re
from flint import arb, ctx, fmpz

ctx.prec = 600
CAP = 10**8


def rational(x):
    m,e = x.man_exp()
    return F(int(m))*F(2)**int(e)


def interval(x):
    assert x.is_finite()
    return {"display":x.str(65), "lower":str(rational(x.lower())),
            "upper":str(rational(x.upper()))}


def from_rational(q):
    q=F(q)
    return arb(q.numerator)/q.denominator


def enclosed(data, low="lower", high="upper"):
    l,h=F(data[low]),F(data[high])
    assert l<=h
    return from_rational(l).union(from_rational(h))


def simplest(l,r):
    """A fraction of minimum denominator in a closed positive interval."""
    assert 0<l<=r
    if ceil(l)<=r:
        return F(ceil(l))
    k=floor(l)
    return k+1/simplest(1/(r-k),1/(l-k))


def square_away_2_3(n):
    for p in (2,3):
        while n%p==0:
            n//=p
    return isqrt(n)**2==n


def compare(base):
    inputs={}
    def read(name):
        raw=(base/name).read_bytes()
        inputs[name]={"sha256":hashlib.sha256(raw).hexdigest(),"bytes":len(raw)}
        return raw.decode()
    line=next(l for l in read("value.out").splitlines()
              if l.startswith("derivative order=2 "))
    lo,hi=map(F,re.search(r"L=\[([^,]+),([^\]]+)\]",line).groups())
    assert lo<=hi
    L=from_rational(lo).union(from_rational(hi))
    text=read("pari.out")
    match=re.search(r"(?:Lsecond_at_2|L''\(2\))\s*=\s*(\S+)",text)
    assert match, "PARI second derivative missing"
    numerical=F(match.group(1))
    assert lo<=numerical<=hi, "PARI decimal outside certified derivative enclosure"
    out={"schema":1,"candidate_bound":CAP,"inputs":inputs,
         "derivative":interval(L), "PARI_numerical_derivative":str(numerical),
         "PARI_inside_certified_derivative":True}
    path=base/"frames.json"
    if not path.exists():
        return {**out,"status":"blocked","reason":"frames.json unavailable; ratio not computed"}
    frames=json.loads(read("frames.json"))
    rows=frames.get("signed_target_log_corrections")
    valid=(isinstance(rows,list) and len(rows)==3
           and all(isinstance(row,dict) and all(
               str(p).isdigit() and int(p)>=2 and fmpz(int(p)).is_prime()
               and isinstance(v,int) and not isinstance(v,bool)
               for p,v in row.items()) for row in rows)
           and frames.get("complete") is not False
           and frames.get("status") not in ("blocked","incomplete","unresolved")
           and not frames.get("unresolved"))
    if not valid:
        return {**out,"status":"blocked","reason":"absolute frame corrections incomplete; ratio not computed"}
    green=json.loads(read("green.json"))
    period=json.loads(read("period.json"))
    t=F(green["t"])
    if "t" in frames:
        assert F(frames["t"])==t
    if t==6:
        assert frames.get("square_class_multiplier",35)==35
        multiplier=35
    else:
        multiplier=frames.get("square_class_multiplier")
    assert multiplier is None or (isinstance(multiplier,int) and multiplier>0)
    A=enclosed(green["diagonal"]["AA"][0]["potential_Xi"])
    B=enclosed(green["diagonal"]["BprimeBprime"][0]["potential_Xi"])
    C=enclosed(green["mixed"][0]["potential_Xi"])
    corrections=[sum((arb(int(p)).log()*v for p,v in row.items()),arb(0))
                 for row in rows]
    aa,bb,ab=(-A+corrections[0])/4,16*(-B+corrections[1]),(-C+corrections[2])/4
    R=aa*bb-ab**2
    out.update({"t":str(t),"H_C":{"AA":interval(aa),"BB":interval(bb),"AB":interval(ab)},
                "R":interval(R),"square_class_multiplier":multiplier})
    if not (aa>0 and R>0):
        return {**out,"status":"sign_or_singularity_failure","reason":"positive height matrix not certified; ratio not computed"}
    omega=enclosed(period["Omega_DW_n3"],"lo","hi")
    assert omega>0
    q=L/(2*omega*R)
    qpari=from_rational(numerical)/(2*omega*R)
    out.update({"Omega":interval(omega),"q":interval(q),
                "q_using_numerical_PARI":interval(qpari)})
    lower,upper=rational(q.lower()),rational(q.upper())
    if lower<=0:
        return {**out,"status":"ratio_sign_failure"}
    closest=simplest(lower,upper)
    assert lower<=closest<=upper
    # Distinct reduced fractions with denominators <= CAP have distance >= CAP^-2.
    # Thus the minimum-denominator fraction is the only possible registered match.
    assert upper-lower<F(1,CAP**2), "interval too wide for registered-list separation proof"
    matches=[closest] if max(closest.numerator,closest.denominator)<=CAP else []
    tests=[]
    for candidate in matches:
        scaled=None if multiplier is None else candidate*multiplier
        tests.append({"candidate":str(candidate),"conditional_square_class":
                      None if scaled is None else
                      square_away_2_3(scaled.numerator) and square_away_2_3(scaled.denominator),
                      "scaled_candidate":None if scaled is None else str(scaled)})
    out.update({"status":"complete","all_registered_matches":[str(x) for x in matches],
                "least_denominator_fraction":str(closest),"minimum_denominator":closest.denominator,
                "registered_matches_complete":True,"secondary_tests":tests})
    return out


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("case_directory",type=Path)
    args=p.parse_args()
    print(json.dumps(compare(args.case_directory),sort_keys=True,indent=2))
