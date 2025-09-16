import numpy as np
from pycryptosat import Solver
from pysat.solvers import Cadical103
from pysat.formula import IDPool, CNF
from time import time
from sat_基本操作 import *
from 基本操作杂 import *


bk=128

def tinyjambu(rd,wt,type,isKP):

    M= Cadical103()
    vp = IDPool()
    #difference of state
    diff=[vp.id() for i in range(rd+bk)]
    #output difference of andgate
    andgate=[vp.id() for i in range(rd)]

    act=[vp.id() for i in range(rd)]
    #cons the state and difference
    #update NLFSR
    for i in range(rd):
        xor(M,[diff[i+bk],diff[i],diff[i+47],diff[i+91],andgate[i]],0)
    if isKP==0:
        #cons the difference of andgate
        for i in range(rd-15):
            #85=1
            M.add_clause([-diff[i+85],act[i]])
            #00
            M.add_clause([diff[i + 70],diff[i + 85], -act[i]])
            M.add_clause([diff[i + 70], diff[i + 85], -andgate[i]])
            #100
            M.add_clause([-diff[i + 70], diff[i + 85],diff[i + 100], act[i]])
            # 101
            M.add_clause([-diff[i + 70], diff[i + 85], -diff[i + 100], -act[i]])
            M.add_clause([-diff[i + 70], diff[i + 85], -diff[i + 100], andgate[i],-andgate[i+15]])
            M.add_clause([-diff[i + 70], diff[i + 85], -diff[i + 100], -andgate[i], andgate[i + 15]])
        for i in range(rd-15,rd):
            #diff=1->act=1
            Or(M,[diff[i+70],diff[i+85]],act[i])
            #00->0
            M.add_clause([diff[i+70],diff[i+85],-andgate[i]])
    elif isKP==1:
        # cons the difference of andgate
        for i in range(43):
            eqc(M, act[i], 0)
            # 00
            M.add_clause([diff[i + 70], diff[i + 85], -andgate[i]])
            # 101
            M.add_clause([-diff[i + 70], diff[i + 85], -diff[i + 100], andgate[i], -andgate[i + 15]])
            M.add_clause([-diff[i + 70], diff[i + 85], -diff[i + 100], -andgate[i], andgate[i + 15]])
        for i in range(43, 58):
            # 11
            M.add_clause([-diff[i + 70], -diff[i + 85], act[i]])
            # 01
            M.add_clause([diff[i + 70], -diff[i + 85], -act[i]])
            # 00
            M.add_clause([diff[i + 70], diff[i + 85], -act[i]])
            M.add_clause([diff[i + 70], diff[i + 85], -andgate[i]])
            # 100
            M.add_clause([-diff[i + 70], diff[i + 85], diff[i + 100], act[i]])
            # 101
            M.add_clause([-diff[i + 70], diff[i + 85], -diff[i + 100], -act[i]])
            M.add_clause([-diff[i + 70], diff[i + 85], -diff[i + 100], andgate[i], -andgate[i + 15]])
            M.add_clause([-diff[i + 70], diff[i + 85], -diff[i + 100], -andgate[i], andgate[i + 15]])
        for i in range(58, rd - 15):
            # 85=1
            M.add_clause([-diff[i + 85], act[i]])
            # 00
            M.add_clause([diff[i + 70], diff[i + 85], -act[i]])
            M.add_clause([diff[i + 70], diff[i + 85], -andgate[i]])
            # 100
            M.add_clause([-diff[i + 70], diff[i + 85], diff[i + 100], act[i]])
            # 101
            M.add_clause([-diff[i + 70], diff[i + 85], -diff[i + 100], -act[i]])
            M.add_clause([-diff[i + 70], diff[i + 85], -diff[i + 100], andgate[i], -andgate[i + 15]])
            M.add_clause([-diff[i + 70], diff[i + 85], -diff[i + 100], -andgate[i], andgate[i + 15]])
        for i in range(rd - 15, rd):
            # diff=1->act
            Or(M, [diff[i + 70], diff[i + 85]], act[i])
            # 00->0
            M.add_clause([diff[i + 70], diff[i + 85], -andgate[i]])
    else:
        print('isKP is wrong')
        exit()
    if type==1:
        for i in range(96):
            eqc(M,diff[i],0)
        M.add_clause(diff[96:128])
    elif type==2:
        for i in range(-128, -32):
            eqc(M, diff[i], 0)
        M.add_clause(diff[-32:])
    elif type==3:
        for i in range(96):
            eqc(M,diff[i],0)
        M.add_clause(diff[96:128])
        for i in range(-128, -32):
            eqc(M, diff[i], 0)

    elif type==4:
        M.add_clause(diff[:128])
    else:
        print('Type is wrong')
        exit()
    #the wt of differential characteristics
    prob=act
    jia_le_eq(M,prob,wt,vp)

    sat = M.solve()
    print(sat,rd,wt)
    if sat==True:
        res=M.get_model()
        sum=0
        for i in prob:
            sum+=get_value(res,i)
        print(sum)

    return None



if __name__ == '__main__':
    round=1152
    wt=127
    #type=1,2,3,4
    type=4
    #iskp=1 known plaintext condition ; iskp=0 not known plaintext condition
    iskp=0
    t1=time()
    tinyjambu(round,wt,type,iskp)
    get_time(time()-t1)