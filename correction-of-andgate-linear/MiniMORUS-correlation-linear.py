import numpy as np
from pysat.solvers import *
from pysat.formula import IDPool, CNF
from time import time
from sat_基本操作 import *
from 基本操作杂 import *

# list_b=[5,31,7,22,13]
list_b=[13,46,38,7,4]

b0=list_b[0]
b1=list_b[1]
b2=list_b[2]
b3=list_b[3]
b4=list_b[4]

# bk=32
bk=64
nbk=5



def rotate_left(lst, k):
    n = len(lst)
    k = (-k) % n
    return lst[k:] + lst[:k]

def oneround(M,vp,c,index,list_st,list_act,var_st,sout):
    c00=create_list_vp(vp, [bk])
    c01=create_list_vp(vp, [bk])

    s00=sout[0].copy()
    s01=create_list_vp(vp,[bk])
    s02=create_list_vp(vp,[bk])
    s03=create_list_vp(vp,[bk])
    s04=create_list_vp(vp,[bk])
    s05=create_list_vp(vp,[bk])


    s10 = sout[1].copy()
    s11=create_list_vp(vp,[bk])
    s12=c01.copy()
    s13=create_list_vp(vp,[bk])
    s14=create_list_vp(vp,[bk])
    s15=create_list_vp(vp,[bk])


    s20 = sout[2].copy()
    s21 = create_list_vp(vp, [bk])
    s22 = create_list_vp(vp, [bk])
    s23 = s02.copy()
    s24 = create_list_vp(vp, [bk])
    s25 = create_list_vp(vp, [bk])



    s30 = sout[3].copy()
    s31 = create_list_vp(vp, [bk])
    s32 = s01.copy()
    s33 = create_list_vp(vp, [bk])
    s34 = s13.copy()


    s40 = sout[4].copy()
    s41 = s12.copy()
    s42 = create_list_vp(vp, [bk])
    s43 = create_list_vp(vp, [bk])
    s44 = s24.copy()



    
    for i in range(bk):
        
        xor(M,[c[i],c00[i],c01[i]],0)
        
        xor(M,[s00[i],c[i],s01[i]],0)
        xor(M,[s01[i-b0],s02[i],s03[i],s04[i],s05[i]],0)

        xor(M, [s10[i],c[i],s11[i],s12[i]], 0)
        xor(M, [s12[i-b1],s13[i],s14[i],s15[i]], 0)

        xor(M, [s20[i],s21[i],s22[i],s23[i],], 0)
        xor(M, [s23[i-b2],s24[i],s25[i]], 0)

        xor(M, [s30[i],s31[i],s32[i],s33[i],s34[i]], 0)

        xor(M, [s40[i],s41[i],s42[i],s43[i],s44[i]], 0)


    for i in range(bk):

        M.add_clause([c00[i],-s21[i]])
        M.add_clause([c00[i], -s31[i]])

        M.add_clause([s01[i], -s11[i]])
        M.add_clause([s01[i], -s22[i]])

        M.add_clause([s23[i], -s33[i]])
        M.add_clause([s23[i], -s42[i]])

        M.add_clause([s34[i], -s43[i]])
        M.add_clause([s34[i], -s03[i]])

        M.add_clause([s44[i], -s04[i]])
        M.add_clause([s44[i], -s14[i]])

    for i in range(bk):

        a=vp.id()
        b=vp.id()
        d=vp.id()
        And(M,[a,s01[i]],b)
        And(M, [-a, s01[i]], d)
        list_st[index][1][i].append([b, s22[i]])
        list_st[index][2][i].append([d, s11[i]])

        a = vp.id()
        b = vp.id()
        d = vp.id()
        And(M, [a, c00[i]], b)
        And(M, [-a, c00[i]], d)
        list_st[index][2][i].append([b, s31[i]])
        list_st[index][3][i].append([d, s21[i]])

        a = vp.id()
        b = vp.id()
        d = vp.id()
        And(M, [a, s23[i]], b)
        And(M, [-a, s23[i]], d)
        list_st[index][3][i].append([b, s42[i]])
        list_st[index][4][i].append([d, s33[i]])

        a = vp.id()
        b = vp.id()
        d = vp.id()
        And(M, [a, s34[i]], b)
        And(M, [-a, s34[i]], d)
        list_st[index][4][i].append([b, s03[i]])
        list_st[index+1][0][i].append([d, s43[i]])

        a = vp.id()
        b = vp.id()
        d = vp.id()
        And(M, [a, s44[i]], b)
        And(M, [-a, s44[i]], d)
        list_st[index+1][0][i].append([b, s14[i]])
        list_st[index+1][1][i].append([d, s04[i]])

    return [s00,s10,s20,s30,s40],[s05,s15,s25,rotate_left(s34,b3),rotate_left(s44,b4)],[s00,s01,s02,s03,s04,s05],[s10,s11,s12,s13,s14,s15],[s20,s21,s22,s23,s24,s25,],[s30,s31,s32,s33,s34,],[s40,s41,s42,s43,s44,],[c00,c01]

def minimorus(rd,wt):
    M = Cadical195()
    vp = IDPool()

    c=create_list_vp(vp,[rd,bk])
    list_sin=[]
    list_sout=[]
    list_s0=[]
    list_s1=[]
    list_s2 = []
    list_s3 = []
    list_s4 = []
    list_sc=[]



    list_st=create_kong_list([],[rd+1,nbk,bk])

    list_act=create_list_vp(vp,[rd+1,nbk,bk])

    var_st=create_list_vp(vp,[rd+1,nbk,bk])

    sout = create_list_vp(vp, [nbk, bk])
    for i in range(nbk):
        for j in range(bk):
            eqc(M,sout[i][j],0)
    for i in range(rd):
        sin,sout,s0,s1,s2,s3,s4,sc=oneround(M,vp,c[i],i,list_st,list_act,var_st,sout)
        list_sin.append(sin.copy())
        list_sout.append(sout.copy())
        list_s0.append(s0.copy())
        list_s1.append(s1.copy())
        list_s2.append(s2.copy())
        list_s3.append(s3.copy())
        list_s4.append(s4.copy())
        list_sc.append(sc.copy())

    for i in range(rd+1):
        for j in range(nbk):
            for k in range(bk):
                if list_st[i][j][k]!=[]:
                    Or(M,[l[0] for l in list_st[i][j][k]],list_act[i][j][k])

    for i in range(rd+1):
        for j in range(nbk):
            for k in range(bk):
                if list_st[i][j][k]!=[]:
                    for l,t in list_st[i][j][k]:
                        M.add_clause([-l,var_st[i][j][k],-t])
                        M.add_clause([-l, -var_st[i][j][k], t])

    for i in range(nbk):
        for j in range(bk):
            eqc(M,sout[i][j],0)





    prob = sat_flatten(list_act)
    eqc(M,c[0][0],1)
    jia_le_eq(M, prob, wt, vp)

    get_Model_para(M)

    sat = M.solve()
    print(sat)
    if sat == True:
        while(sat==True):
            print('round=', rd, 'wt=', wt)
            res = M.get_model()
            list_value=[]
            print('mask_c=[', end='')
            for i in range(rd):
                s=0
                print(end='0x')
                for j in range(bk):
                    if get_value(res,c[i][j])==1:
                        s+=2**j
                list_value.append(s)
                print(end='%016x,'%s)
                print(end='\n')

            print(']')
            print('rd=',rd)

            s=0
            for i in prob:
                s+=get_value(res,i)
            print('wt=',s)

            nlist=[]
            for i in range(rd):
                for j in range(bk):
                    if get_value(res,c[i][j])==1:
                        nlist.append(-c[i][j])
                    else:
                        nlist.append(c[i][j])
            M.add_clause(nlist)
            sat = M.solve()


    return None



# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    rd=4
    wt=8
    t1=time()
    minimorus(rd, wt)
    get_time(time()-t1)
