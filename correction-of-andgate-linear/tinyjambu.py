import numpy as np
from pysat.solvers import Cadical103
from pysat.formula import IDPool, CNF
from time import time
from sat_基本操作 import *
from 基本操作杂 import *


bk=128

def tinyjambu(rd,wt,dict_bonding):
    M = Cadical103()
    vp = IDPool()

    list_mask=[[None for i in range(bk)]for i in range(rd+1)]

    for i in range(bk):
        list_mask[0][i]=vp.id()

    list_st=[[]for i in range(rd+bk)]

    list_act = [None for i in range(rd + bk)]

    for i in range(rd):
        for j in range(bk):
            if j==0:
                list_mask[i+1][bk-1]=list_mask[i][0]
            elif j==47 or j==91:

                list_mask[i + 1][j - 1]=vp.id()
                xor(M,[list_mask[i + 1][j - 1],list_mask[i][j],list_mask[i + 1][bk - 1]],0)

            elif j==70:
                #实际与门的输入mask
                maskst70 = vp.id()
                maskst85 = vp.id()

                M.add_clause([list_mask[i + 1][bk - 1], -maskst70])
                M.add_clause([list_mask[i + 1][bk - 1], -maskst85])

                x = vp.id()

                actand70 = vp.id()
                actand85 = vp.id()
                And(M,[x,list_mask[i+1][bk-1]],actand70)
                And(M, [-x, list_mask[i + 1][bk - 1]], actand85)

                list_st[i + 70].append([actand70, maskst85])
                list_st[i + 85].append([actand85, maskst70])

                list_mask[i + 1][69]=vp.id()
                list_mask[i + 1][84]=vp.id()
                xor(M, [list_mask[i][70], list_mask[i + 1][69], maskst70], 0)
                xor(M, [list_mask[i][85], list_mask[i + 1][84], maskst85], 0)
            elif j==85:

                None
            else:

                list_mask[i + 1][j - 1]=list_mask[i][j]

    nlist = []
    for i in range(rd+bk):
        if list_st[i]==[]:
            None
        else:
            list_act[i]=vp.id()
            nlist.append(list_act[i])

            Or(M,[j[0] for j in list_st[i]],list_act[i])

            st=vp.id()
            for j in list_st[i]:
                M.add_clause([-j[0], j[1], -st])
                M.add_clause([-j[0], -j[1], st])

    print(len(nlist))



    for i in range(bk):
        if i<64 or i>=96:
            eqc(M,list_mask[-1][i],0)
    M.add_clause(list_mask[-1][64:96])

    # jia_le_eq_bonding(M,nlist,wt,vp,dict_bonding)
    jia_le_eq(M,nlist,wt,vp)

    sat = M.solve()
    print(sat)
    get_Model_para(M)
    if sat==True:
        res=M.get_model()
    return None


def jia_le_eq_bonding(s, list, k, vpool,dict_bonding):
    if k > len(list):
        print('k is too large')
        return None
    if k == len(list):
        print('invalid adder')
        return None
    if k <= 0:
        print('k<=0，invalid adder')
        return None

    length = len(list)
    # z = [[vpool.id() for i in range(k)] for i in range(length - 1)]

    z = [[vpool.id() for i in range(j+1)] for j in range(k)]+[[vpool.id() for i in range(k)] for i in range(length - 1-k)]

    eq(s,[list[0],z[0][0]])



    for i in range(1, k):
        s.add_clause([-list[i], z[i][0]])
        s.add_clause([-z[i - 1][0], z[i][0]])
        for j in range(1, i+1):
            s.add_clause([-list[i], -z[i - 1][j - 1], z[i][j]])
        for j in range(1, i ):
            s.add_clause([-z[i - 1][j], z[i][j]])


    for i in range(k, length - 1):
        s.add_clause([-list[i], z[i][0]])
        s.add_clause([-z[i - 1][0], z[i][0]])
        for j in range(1, k):
            s.add_clause([-list[i], -z[i - 1][j - 1], z[i][j]])
            s.add_clause([-z[i - 1][j], z[i][j]])
        s.add_clause([-list[i], -z[i - 1][k - 1]])

    s.add_clause([-list[length - 1], -z[length - 2][k - 1]])


    for i in dict_bonding:
        b=dict_bonding[i][0]
        c=dict_bonding[i][1]
        eqc(s,z[b-1][c-1],1)
    return None


# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    dict_bonding={320:[335,15],384:[399,22]}

    round=740
    wt=63
    print('round:',round,'wt:',wt)
    t1 = time()
    tinyjambu(round, wt, dict_bonding)
    get_time(time() - t1)
