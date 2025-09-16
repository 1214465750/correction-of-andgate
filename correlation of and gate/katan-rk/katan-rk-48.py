import numpy as np
from pysat.solvers import Cadical103
from pysat.formula import IDPool, CNF
from time import time
from sat_基本操作 import *
from 基本操作杂 import *

x=[0,6,3,11,12]
y=[0,9,7,15,13,22]
x1=x[0]
x2=x[1]
x3=x[2]
x4=x[3]
x5=x[4]
y1=y[0]
y2=y[1]
y3=y[2]
y4=y[3]
y5=y[4]
y6=y[5]

bk1=19
bk2=29
IR=[1,1,1,1,1,1,1,0,0,0,1,1,0,1,0,1,0,1,0,1,1,1,1,0,1,1,0,0,1,1,0,0,1,0,1,0,0,1,0,0,0,1,0,0,0,1,1,0,0,0,1,1,1,1,0,0,0,0,1,0,0,0,0,1,0,1,0,0,0,0,0,1,1,1,1,1,0,0,1,1,1,1,1,1,0,1,0,1,0,0,0,1,0,1,0,1,0,0,1,1,0,0,0,0,1,1,0,0,1,1,1,0,1,1,1,1,1,0,1,1,1,0,1,0,0,1,0,1,0,1,1,0,1,0,0,1,1,1,0,0,1,1,0,1,1,0,0,0,1,0,1,1,1,0,1,1,0,1,1,1,1,0,0,1,0,1,1,0,1,1,0,1,0,1,1,1,0,0,1,0,0,1,0,0,1,1,0,1,0,0,0,1,1,1,0,0,0,1,0,0,1,1,1,1,0,1,0,0,0,0,1,1,1,0,1,0,1,1,0,0,0,0,0,1,0,1,1,0,0,1,0,0,0,0,0,0,1,1,0,1,1,1,0,0,0,0,0,0,0,1,0,0,1,0,]


def katan(rd,wt):
    M = Cadical103()
    vp = IDPool()
    #
    drk = [vp.id() for i in range(rd)]
    if rd <= 80:
        None
    else:
        for i in range(80, rd):
            xor(M, [drk[i], drk[i - 80], drk[i - 61], drk[i - 50], drk[i - 13], ], 0)
    #diff
    dl1 = [vp.id() for i in range(rd + bk1)]
    dl2 = [vp.id() for i in range(rd + bk2)]
    #state
    stl1 = [vp.id() for i in range(rd + bk1)]
    stl2 = [vp.id() for i in range(rd + bk2)]
    #state is act?
    actstl1 = [vp.id() for i in range(rd + bk1)]
    actstl2 = [vp.id() for i in range(rd + bk2)]
    actagt21 = [vp.id() for i in range(rd)]
    actagt22 = [vp.id() for i in range(rd)]
    #out diff of andgate
    agt1=[vp.id() for i in range(rd)]
    agt21 = [vp.id() for i in range(rd)]
    agt22 = [vp.id() for i in range(rd)]
    #update NLFSR
    for i in range(rd):
        if IR[i//2]==0:
            xor(M,[dl1[i],dl1[i+x2],agt1[i],dl2[i+bk2],drk[2*(i//2)]],0)
        else:
            xor(M, [dl1[i], dl1[i+x2], agt1[i],dl1[i+x5], dl2[i+bk2],drk[2*(i//2)]], 0)
        xor(M, [dl2[i], dl2[i+y2], agt21[i], agt22[i], dl1[i+bk1],drk[2*(i//2)+1]], 0)
    #cons diff
    for i in range(rd):
        #l1 11
        M.add_clause([-dl1[i+x3],-dl1[i+x4],actstl1[i+x3]])
        #l1 10
        M.add_clause([-dl1[i+x3], dl1[i+x4], actstl1[i+x4]])
        M.add_clause([-dl1[i+x3], dl1[i+x4], stl1[i+x4],-agt1[i]])
        M.add_clause([-dl1[i+x3], dl1[i+x4], -stl1[i+x4], agt1[i]])
        # l1 01
        M.add_clause([dl1[i+x3], -dl1[i+x4], actstl1[i+x3]])
        M.add_clause([dl1[i+x3], -dl1[i+x4], stl1[i+x3], -agt1[i]])
        M.add_clause([dl1[i+x3], -dl1[i+x4], -stl1[i+x3], agt1[i]])
        # l1 00
        M.add_clause([dl1[i+x3], dl1[i+x4],-agt1[i]])

        # l21 11
        M.add_clause([-dl2[i+y3], -dl2[i+y4], actagt21[i]])
        # l21 10
        M.add_clause([-dl2[i+y3], dl2[i+y4], actstl2[i+y4]])
        M.add_clause([-dl2[i+y3], dl2[i+y4], stl2[i+y4], -agt21[i]])
        M.add_clause([-dl2[i+y3], dl2[i+y4], -stl2[i+y4], agt21[i]])
        # l21 01
        M.add_clause([dl2[i+y3], -dl2[i+y4], actstl2[i+y3]])
        M.add_clause([dl2[i+y3], -dl2[i+y4], stl2[i+y3], -agt21[i]])
        M.add_clause([dl2[i+y3], -dl2[i+y4], -stl2[i+y3], agt21[i]])
        # l21 00
        M.add_clause([dl2[i+y3], dl2[i+y4], -agt21[i]])

        # l22 11
        M.add_clause([-dl2[i+y5], -dl2[i+y6], actagt22[i]])
        # l22 10
        M.add_clause([-dl2[i+y5], dl2[i+y6], actstl2[i+y6]])
        M.add_clause([-dl2[i+y5], dl2[i+y6], stl2[i+y6], -agt22[i]])
        M.add_clause([-dl2[i+y5], dl2[i+y6], -stl2[i+y6], agt22[i]])
        # l22 01
        M.add_clause([dl2[i+y5], -dl2[i+y6], actstl2[i+y5]])
        M.add_clause([dl2[i+y5], -dl2[i+y6], stl2[i+y5], -agt22[i]])
        M.add_clause([dl2[i+y5], -dl2[i+y6], -stl2[i+y5], agt22[i]])
        # l22 00
        M.add_clause([dl2[i+y5], dl2[i+y6], -agt22[i]])

    #input diff is not 0
    M.add_clause(dl1[:bk1]+dl2[:bk2])
    if rd <= 80:
        M.add_clause(drk)
    else:
        M.add_clause(drk[:80])
    prob = actstl1 + actstl2 + actagt21 + actagt22
    jia_le_eq(M,prob,wt,vp)
    sat=M.solve()
    print(sat)
    if sat==True:
        res=M.get_model()
        print(end='din1=[')
        for i in range(bk1-1,-1,-1):
            a=get_value(res,dl1[i])
            print(a,end=',')
        print(']')
        print(end='dout1=[')
        for i in range(rd+bk1-1,rd-1,-1):
            a=get_value(res,dl1[i])
            print(a,end=',')
        print(']')
        print(end='din2=[')
        for i in range(bk2-1,-1,-1):
            a=get_value(res,dl2[i])
            print(a,end=',')
        print(']')
        print(end='dout2=[')
        for i in range(rd+bk2-1,rd-1,-1):
            a=get_value(res,dl2[i])
            print(a,end=',')
        print(']')
        print(end='dmk=[')
        for i in range(80):
            a = get_value(res, drk[i])
            print(a, end=',')
        print(']')

        print('rd=',rd//2)
        ss = 0
        for i in prob:
            ss += get_value(res, i)
        print(ss)
if __name__ == '__main__':
    round=60
    wt=11
    t1=time()
    katan(2*round,wt)
    t=time()-t1
    get_time(t)