import numpy as np
def xor(s, list, const):
    length = len(list)
    list = np.array(list)
    # print('length',length)
    lis = np.zeros((2 ** length, length), dtype=np.bool_)
    for i in range(length):
        block_len = 2 ** (length - i - 1)
        block_num = 2 ** (i + 1)
        for j in range(block_num):
            if j % 2 == 1:
                lis[j * block_len:(j + 1) * block_len, i] = 1
    c = lis.sum(axis=1)
    # print("c",c)
    d = c % 2
    # print("d", d)
    e = np.array([-1 for i in range(length)])
    f = 1 - const
    for i in range(2 ** length):
        if d[i] == f:
            # print("i",i)
            s.add_clause(((e ** lis[i]) * list).tolist())
    return None


# 变量相加小于等于k 原版
'''def jia_le_eq(s, list, k,vpool):
    if k > len(list):
        print('k太大了')
        return None
    if k==len(list):
        print('一定有解，无效加法器')
        return None
    if k <= 0:
        print('k小于等于0，无效加法器')
        return None

    length = len(list)
    z = [[vpool.id() for i in range(k)] for i in range(length - 1)]

    s.add_clause([-list[0], z[0][0]])
    s.add_clause([list[0], -z[0][0]])

    for i in range(1, k):
        s.add_clause([-z[0][i]])

    for i in range(1, length - 1):
        s.add_clause([-list[i], z[i][0]])
        s.add_clause([-z[i - 1][0], z[i][0]])
        for j in range(1, k):
            s.add_clause([-list[i], -z[i - 1][j - 1], z[i][j]])
            s.add_clause([-z[i - 1][j], z[i][j]])
        s.add_clause([-list[i], -z[i - 1][k - 1]])
    s.add_clause([-list[length - 1], -z[length - 2][k - 1]])
    return None'''
#加法器 简化变量版
def jia_le_eq(s, list, k, vpool):
    if k > len(list):
        print('k太大了')
        return None
    if k == len(list):
        print('一定有解，无效加法器')
        return None
    if k <= 0:
        print('k小于等于0，无效加法器')
        return None

    length = len(list)
    # z = [[vpool.id() for i in range(k)] for i in range(length - 1)]

    z = [[vpool.id() for i in range(j+1)] for j in range(k)]+[[vpool.id() for i in range(k)] for i in range(length - 1-k)]

    eq(s,[list[0],z[0][0]])


    #前段
    for i in range(1, k):
        s.add_clause([-list[i], z[i][0]])
        s.add_clause([-z[i - 1][0], z[i][0]])
        for j in range(1, i+1):
            s.add_clause([-list[i], -z[i - 1][j - 1], z[i][j]])
        for j in range(1, i ):
            s.add_clause([-z[i - 1][j], z[i][j]])

    #后端
    for i in range(k, length - 1):
        s.add_clause([-list[i], z[i][0]])
        s.add_clause([-z[i - 1][0], z[i][0]])
        for j in range(1, k):
            s.add_clause([-list[i], -z[i - 1][j - 1], z[i][j]])
            s.add_clause([-z[i - 1][j], z[i][j]])
        s.add_clause([-list[i], -z[i - 1][k - 1]])

    s.add_clause([-list[length - 1], -z[length - 2][k - 1]])
    return None

def jia_le_eq_desprate(s,lis2,lis3,k,vpool):
    if k==0:
        print('k=0,出问题')
        exit()

    len1 = len(lis2)
    len2 = len(lis3)
    lis=lis2+lis3
    z=[[vpool.id() for i in range(k)] for j in range(len1+len2-1)]
    for i in range(len1+len2):
        if i==0:
            eq(s,[lis[i],z[i][0],z[i][1]])
        elif i<=len1-1:
            #赋值
            s.add_clause([-lis[i],z[i][1]])
            #上推
            for j in range(k-1):
                s.add_clause([-z[i][j+1],z[i][j]])
            #进位
            for j in range(k - 2):
                s.add_clause([-lis[i],-z[i-1][j], z[i][j+2]])
            #退位
            s.add_clause([-lis[i],-z[i-1][k-1]])
            s.add_clause([-lis[i], -z[i - 1][k-2]])
            #平推
            for j in range(k):
                s.add_clause([-z[i-1][j],z[i][j]])
        elif i<=len1+len2-2:
            # 赋值
            s.add_clause([-lis[i], z[i][2]])
            # 上推
            for j in range(k - 1):
                s.add_clause([-z[i][j + 1], z[i][j]])
            # 进位
            for j in range(k - 3):
                s.add_clause([-lis[i], -z[i - 1][j], z[i][j + 3]])
            # 退位
            s.add_clause([-lis[i], -z[i - 1][k-1]])
            s.add_clause([-lis[i], -z[i - 1][k-2]])
            s.add_clause([-lis[i], -z[i - 1][k-3]])
            # 平推
            for j in range(k):
                s.add_clause([-z[i - 1][j], z[i][j]])
        elif i==len1+len2-1:
            # 退位
            s.add_clause([-lis[i], -z[i - 1][k-1]])
            s.add_clause([-lis[i], -z[i - 1][k-2]])
            s.add_clause([-lis[i], -z[i - 1][k-3]])


    return None

#用于求所有解
def jia_le_eq_1_1(m,list,k,vpool,):
    if k > len(list):
        print('k太大了')
        exit()
        return None
    if k == len(list):
        print('一定有解，无效加法器')
        exit()
        return None
    if k==1:
        print('求和为1，不用求了')
        exit()
        return None
    if k <= 0:
        print('k小于等于0，无效加法器')
        exit()
        return None
    
    length=len(list)
    #创建S变量
    list_s=[None]*(length-1)
    for i in range(length-1):
        list_s[i]=[vpool.id() for i in range(min(i+1,k))]

    #添加约束
    #x0约束
    m.add_clause([-list[0],list_s[0][0]])
    m.add_clause([list[0], -list_s[0][0]])
    #小于k部分的约束
    for i in range(1,k):
        for j in range(i):
            #取值为0
            #直接平移
            m.add_clause([list[i],list_s[i-1][j],-list_s[i][j]])
            m.add_clause([list[i], -list_s[i - 1][j], list_s[i][j]])
            #新位置为0
            m.add_clause([list[i],-list_s[i][i]])
            # 取值为1
            #新的底部为1
            m.add_clause([-list[i],list_s[i][0]])
            # 差一个位置平移
            m.add_clause([-list[i], list_s[i - 1][j], -list_s[i][j+1]])
            m.add_clause([-list[i], -list_s[i - 1][j], list_s[i][j+1]])
    #等于k部分
    for i in range(k,length-1):
        for j in range(k):
            #取值为0
            #直接平移
            m.add_clause([list[i], list_s[i - 1][j], -list_s[i][j]])
            m.add_clause([list[i], -list_s[i - 1][j], list_s[i][j]])
        for j in range(k-1):
            #取值为1
            # 新的底部为1
            m.add_clause([-list[i], list_s[i][0]])
            # 差一个位置平移
            m.add_clause([-list[i], list_s[i - 1][j], -list_s[i][j + 1]])
            m.add_clause([-list[i], -list_s[i - 1][j], list_s[i][j + 1]])

        m.add_clause([-list_s[i-1][k-1],-list[i]])
    m.add_clause([-list[length - 1], -list_s[length - 2][k - 1]])

    return None


def And(s, list, b):
    for i in list:
        s.add_clause([i, -b])
    lis = list.copy()
    for i in range(len(lis)):
        lis[i] = -list[i]
    s.add_clause(lis + [b])

    return None
def eq(s, list):
    for i in range(len(list) - 1):
        s.add_clause([list[i], -list[i + 1]])
        s.add_clause([-list[i], list[i + 1]])

def Or(s, list, b):
    s.add_clause(list + [-b])
    for i in list:
        s.add_clause([-i, b])
    return None

def eqc(s,var,value):
    if value==1:
        s.add_clause([var])
    elif value==0:
        s.add_clause([-var])
    else:
        print('常数复制错误')
        exit()



