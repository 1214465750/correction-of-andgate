import math

import numpy as np

IR=[1,1,1,1,1,1,1,0,0,0,1,1,0,1,0,1,0,1,0,1,1,1,1,0,1,1,0,0,1,1,0,0,1,0,1,0,0,1,0,0,0,1,0,0,0,1,1,0,0,0,1,1,1,1,0,0,0,0,1,0,0,0,0,1,0,1,0,0,0,0,0,1,1,1,1,1,0,0,1,1,1,1,1,1,0,1,0,1,0,0,0,1,0,1,0,1,0,0,1,1,0,0,0,0,1,1,0,0,1,1,1,0,1,1,1,1,1,0,1,1,1,0,1,0,0,1,0,1,0,1,1,0,1,0,0,1,1,1,0,0,1,1,0,1,1,0,0,0,1,0,1,1,1,0,1,1,0,1,1,1,1,0,0,1,0,1,1,0,1,1,0,1,0,1,1,1,0,0,1,0,0,1,0,0,1,1,0,1,0,0,0,1,1,1,0,0,0,1,0,0,1,1,1,1,0,1,0,0,0,0,1,1,1,0,1,0,1,1,0,0,0,0,0,1,0,1,1,0,0,1,0,0,0,0,0,0,1,1,0,1,1,1,0,0,0,0,0,0,0,1,0,0,1,0,]


def getrk(mk):
    rk = np.zeros(254 * 2, dtype=np.bool_)
    rk[:80]=mk
    for i in range(80,254*2):
        rk[i]=rk[i-80]^rk[i-61]^rk[i-50]^rk[i-13]
    return rk
def oneenc(l1,l2,k1,k2,ir):
    a=l1[:,12]^l1[:,7]^(l1[:,8]&l1[:,5])^(ir&l1[:,3])^k1
    b=l2[:,18]^l2[:,7]^(l2[:,12]&l2[:,10])^(l2[:,8]&l2[:,3])^k2
    l1[:,1:]=l1[:,:-1]
    l1[:,0]=b
    l2[:,1:] = l2[:,:-1]
    l2[:,0] = a
    return l1,l2


def enc(rd,din1,dout1,din2,dout2):
    jishu=0
    block=2**16
    mk = np.random.randint(0,2,80, dtype=np.bool_)
    rk = getrk(mk)

    l1 = np.random.randint(0,2,(block,13),dtype=np.bool_)
    l2 = np.random.randint(0, 2, (block,19), dtype=np.bool_)
    l3=l1^din1
    l4=l2^din2
    for i in range(rd):
        l1,l2=oneenc(l1,l2,rk[2*i],rk[2*i+1],IR[i])
        l3,l4=oneenc(l3,l4,rk[2*i],rk[2*i+1],IR[i])
    diffout1 = dout1^l1^l3
    diffout2 = dout2 ^ l2 ^ l4


    b=np.all(diffout1 == 0, axis=1)&np.all(diffout2 == 0, axis=1)

    jishu+=np.sum(b)


    if jishu==0:
        print('there is no one satisfy the condition')
    else:
        print(-math.log2(block/jishu))

if  __name__ == '__main__':
    rd=42
    din1=[0,0,0,0,0,0,0,0,0,1,0,0,0,]
    dout1=[0,0,0,1,0,0,0,1,0,0,0,0,0,]
    din2=[0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,]
    dout2=[0,0,0,0,0,0,1,0,0,0,0,1,0,0,0,0,0,0,0,]

    
    din1=np.array(din1,dtype=np.bool_)
    dout1=np.array(dout1,dtype=np.bool_)
    din2=np.array(din2,dtype=np.bool_)
    dout2=np.array(dout2,dtype=np.bool_)

    enc(rd,din1,dout1,din2,dout2)