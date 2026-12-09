# usage: gen_fix.py CHAR JFILE : fixed loci on V(J) of each conjugacy-class representative of the vertex stabiliser
import sys, json
char, jf = sys.argv[1], sys.argv[2]
d = json.load(open('group_action.json'))
X = 'a1,a2,a3,a4,b1,b2,b3,b4,c1,c2,c3,c4'.split(',')
p = f"ring r={char},({','.join(X)}),dp;\noption(redSB);\nLIB \"primdec.lib\";\nexecute(\"ideal J=\"+read(\"{jf}\")+\";\");\nJ=std(J);\nmatrix Lv[12][1]={','.join(X)};\n"
for i, c in enumerate(d['classes']):
    if c['order'] == 1: continue
    p += f"matrix G{i}[12][12]={','.join(v for row in c['matrix'] for v in row)};\nmatrix P{i}=concat(Lv,G{i}*Lv);\n"
    p += f"ideal F{i}=std(J+minor(P{i},2)); ideal R{i}=std(radical(F{i}));\n\"CLASS {i} order {c['order']} size {c['class_size']} trace {c['trace']}\"; \"DIM\"; dim(R{i}); \"MULT\"; mult(R{i});\n"
p += "quit;\n"
open('fix.sing', 'w').write(p)
