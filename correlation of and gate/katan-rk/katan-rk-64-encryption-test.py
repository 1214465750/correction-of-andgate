import math

import numpy as np

IR=[1,1,1,1,1,1,1,0,0,0,1,1,0,1,0,1,0,1,0,1,1,1,1,0,1,1,0,0,1,1,0,0,1,0,1,0,0,1,0,0,0,1,0,0,0,1,1,0,0,0,1,1,1,1,0,0,0,0,1,0,0,0,0,1,0,1,0,0,0,0,0,1,1,1,1,1,0,0,1,1,1,1,1,1,0,1,0,1,0,0,0,1,0,1,0,1,0,0,1,1,0,0,0,0,1,1,0,0,1,1,1,0,1,1,1,1,1,0,1,1,1,0,1,0,0,1,0,1,0,1,1,0,1,0,0,1,1,1,0,0,1,1,0,1,1,0,0,0,1,0,1,1,1,0,1,1,0,1,1,1,1,0,0,1,0,1,1,0,1,1,0,1,0,1,1,1,0,0,1,0,0,1,0,0,1,1,0,1,0,0,0,1,1,1,0,0,0,1,0,0,1,1,1,1,0,1,0,0,0,0,1,1,1,0,1,0,1,1,0,0,0,0,0,1,0,1,1,0,0,1,0,0,0,0,0,0,1,1,0,1,1,1,0,0,0,0,0,0,0,1,0,0,1,0,]

x=[0,9,4,13,15]
y=[0,13,5,17,24,29]
x1=24
x2=15
x3=20
x4=11
x5=9
y1=38
y2=25
y3=33
y4=21
y5=14
y6=9

bk1=25
bk2=39

def getrk(mk):
    rk = np.zeros(254 * 2, dtype=np.bool_)
    rk[:80]=mk
    for i in range(80,254*2):
        rk[i]=rk[i-80]^rk[i-61]^rk[i-50]^rk[i-13]
    return rk
def oneenc(l1,l2,k1,k2,ir):
    a=l1[:,x1]^l1[:,x2]^(l1[:,x3]&l1[:,x4])^(ir&l1[:,x5])^k1
    b=l2[:,y1]^l2[:,y2]^(l2[:,y3]&l2[:,y4])^(l2[:,y5]&l2[:,y6])^k2
    l1[:,1:]=l1[:,:-1]
    l1[:,0]=b
    l2[:,1:] = l2[:,:-1]
    l2[:,0] = a
    return l1,l2


def enc(rd,din1,dout1,din2,dout2,dmk):
    jishu=0
    block=2**20
    mk = np.random.randint(0,2,80, dtype=np.bool_)
    rk = getrk(mk)
    mk2=mk^dmk
    rk2 = getrk(mk2)
    l1 = np.random.randint(0,2,(block,bk1),dtype=np.bool_)
    l2 = np.random.randint(0, 2, (block,bk2), dtype=np.bool_)
    l3=l1^din1
    l4=l2^din2
    for i in range(rd):
        l1, l2 = oneenc(l1, l2, rk[2 * i], rk[2 * i + 1], IR[i])
        l1, l2 = oneenc(l1, l2, rk[2 * i], rk[2 * i + 1], IR[i])
        l1, l2 = oneenc(l1, l2, rk[2 * i], rk[2 * i + 1], IR[i])
        l3, l4 = oneenc(l3, l4, rk2[2 * i], rk2[2 * i + 1], IR[i])
        l3, l4 = oneenc(l3, l4, rk2[2 * i], rk2[2 * i + 1], IR[i])
        l3, l4 = oneenc(l3, l4, rk2[2 * i], rk2[2 * i + 1], IR[i])
    diffout1 = dout1^l1^l3
    diffout2 = dout2 ^ l2 ^ l4

    # print(np.all(diffout1 == 0, axis=1))
    # print(np.all(diffout2 == 0, axis=1))
    b=np.all(diffout1 == 0, axis=1)&np.all(diffout2 == 0, axis=1)
    # print(b)
    jishu+=np.sum(b)
    # if np.all(diffout1 == 0)==True and np.all(diffout2 == 0)==True:
    #     jishu+=1
    # print(np.all(diffout1 == 0,axis=1))
    # print(np.all(diffout2==0))
    # print(diffout1,diffout2)

    if jishu==0:
        print('there is no one satisfy the condition')
    else:
        print(-math.log2(block/jishu))

if  __name__ == '__main__':
    din1 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, ]
    dout1 = [1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, ]
    din2 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1,
            0, 0, 1, ]
    dout2 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
             0, 0, 0, ]
    dmk = [0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0,
           0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
           0, 0, 0, 0, 0, 0, 0, 0, ]
    rd = 57

    
    din1=np.array(din1,dtype=np.bool_)
    dout1=np.array(dout1,dtype=np.bool_)
    din2=np.array(din2,dtype=np.bool_)
    dout2=np.array(dout2,dtype=np.bool_)
    dmk = np.array(dmk, dtype=np.bool_)

    enc(rd,din1,dout1,din2,dout2,dmk)