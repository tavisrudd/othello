"""Midpoint mixed zero-arc mesh using the same cusp-origin source."""
import argparse
from flint import acb,acb_mat,arb,ctx
from check import initial,diag,I
from periods import sym_five
from chen import endpoint,integrate_chen_path


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--digits',type=int,default=100);ap.add_argument('--order',type=int,default=70);ap.add_argument('--steps',type=int,default=60);args=ap.parse_args();ctx.dps=args.digits;ctx.cap=args.order
    coef,periods,v=initial(args.order,args.steps);start=acb(7);recip=acb(arb(27)/7)
    rp,rv,_,_=diag.path([start,start+3*I,recip+3*I,recip],periods,v,coef,args.order)
    er=rp[0];eu=periods[0]
    source=acb_mat([[x,x.conjugate()] for x in er]);target=acb_mat([[-arb(7)*x/3,(-arb(7)*x/3).conjugate()] for x in eu]);R=target*source.inv()
    print('isogeny matrix')
    for i in range(2):print([R[i,j].str(20) for j in range(2)])
    matrix=[[-1,-1],[1,-2]]
    assert all(abs(R[i,j]-matrix[i][j]).abs_upper() < arb('1e-30') for i in range(2) for j in range(2))
    assert matrix[0][0]*matrix[1][1]-matrix[0][1]*matrix[1][0] == 3
    transform=sym_five(list(zip(*matrix)))
    b=[sum(x*y for x,y in zip(row,rv))/3**5 for row in transform]
    r=arb(5).sqrt();p=arb(27).sqrt();w=27/r
    poles=[acb(r),-acb(r),acb(w),-acb(w),acb(p),-acb(p)]
    cm=p*I
    cp,cv,_,n=integrate_chen_path([start,start+3*I,cm],periods,(v,b),poles,coef,args.order,True)
    origin=endpoint(cp,cv)
    print('MIDPOINT ONLY; no propagated error')
    print('CM path steps',n)
    for y in (1,2,3,4,5,6,8):
        t=acb(0,y)
        pp,vv,integral,n=integrate_chen_path([cm,t],cp,cv,poles,coef,args.order,True)
        height=(-2*arb.pi()*(endpoint(pp,vv)-origin+integral).imag).mid()
        z=(5*y*y+729)/(y*y+5)
        print('u=%di z=%.12g steps=%d mixed=%s'%(y,z,n,height.str(20)),flush=True)

if __name__=='__main__':main()
