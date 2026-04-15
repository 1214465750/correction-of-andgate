import math
from  time import  time
import numpy as np
import cupy as cp
from sat_基本操作 import *
from 基本操作杂 import *

# list_b=[5,31,7,22,13]
list_b=[13,46,38,7,4]
# list_b=[1,2,3,4,5]
# list_b=[0,0,0,0,0]
# list_b=[3,13,9,11,8]
b0=list_b[0]
b1=list_b[1]
b2=list_b[2]
b3=list_b[3]
b4=list_b[4]



bk=64
nbk=5
def sl(a,b):
    b=b%bk
    c=2**bk-1
    return ((a << b) ^ (a >> (bk - b))) & c



def oneupdate(s,m,data):

    c=m^(s[:,2]&s[:,3])^s[:,1]^s[:,0]
    s[:,0]=sl(s[:,0]^(s[:,1]&s[:,2])^s[:,3],b0)
    s[:,1]=sl(s[:,1]^m^(s[:,2]&s[:,3])^s[:,4],b1)
    s[:,2]=sl(s[:,2]^m^(s[:,3]&s[:,4])^s[:,0],b2)
    s[:,3]=sl(s[:,3]^m^(s[:,4]&s[:,0])^s[:,1],b3)
    s[:,4]=sl(s[:,4]^m^(s[:,0]&s[:,1])^s[:,2],b4)
    return s,c

def tes(rd,mask_c):
    block=2**4
    data=2**24
    val=0
    m = cp.random.randint(0, 2 ** bk, data, dtype=cp.uint64)
    # m=cp.zeros(data,dtype=cp.uint64)
    for xx in range(block):
        state=cp.random.randint(0,2**bk, (data, nbk,),dtype=cp.uint64)
        # m=cp.random.randint(0,2**bk, data,dtype=cp.uint64)
        c = cp.zeros((data, rd),dtype=cp.uint64)
        for i in range(rd):
            state,c[:,i]=oneupdate(state,m[i],data)
        a=c&mask_c

        b = a[:, 0]
        for i in range(rd-1):
            b^=a[:,i+1]

        s=cp.zeros(data,dtype=cp.bool_)
        for i in range(bk):
            s^=(b%2).astype(cp.bool_)
            b=b>>1



        val+=cp.sum(s)
    print('val=',val)
    p1=val/(data*block)
    print(math.log2(len(s)))
    cor=1-(2*p1)
    print('cor=',cor)
    if cor>1 or cor<-1:
        print('cor is wrong')
    if cor>0:
        print('wt=',-math.log2(cor))
    elif cor<0:
        print('-')
        print('wt=',-math.log2(-cor))
    else:
        print('cor=0')
    return None

if __name__=='__main__':
    rd=4
    mask_c = [0x0000000004000000,
              0x0000008040000100,
              0x0000088000201000,
              0x0000000002000000,
              ]
    mask_c=cp.array(mask_c).astype(cp.uint64)
    t1=time()
    tes(rd, mask_c)
    get_time(time()-t1)