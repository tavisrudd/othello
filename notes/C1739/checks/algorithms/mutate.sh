t(){ # dir file sed-expr cmd
 rm -rf mm; cp -r c84 mm; sed -i "$3" "mm/$1/$2"; cmp -s mm/$1/$2 c84/$1/$2 && echo "NOCHANGE $3"; (cd mm/$1; timeout 60 ../../run.sh $4 --check >/dev/null 2>o.txt; echo "$1 :: $3 -> exit $? $(tail -1 o.txt|cut -c1-90)"); }
t replay tail_bounds.py 's/var+(t-mu)\*\*2/var+(t-mu+1)**2/' verify.py
t replay paired.json 's/"ambiguous_bins":65/"ambiguous_bins":66/' verify.py
grep -n "isqrt\|// *r\|qM\|b+r\|(J" c84/packing-replay/check.py | head
