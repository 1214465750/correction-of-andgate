import numpy as np
from collections import Counter
from pysat.solvers import Cadical103
from pysat.formula import IDPool, CNF
import math


def extract_odd_occurrences(input_list):
    count_dict = Counter(input_list)
    odd_occurrences = [num for num, count in count_dict.items() if count % 2 == 1]
    return odd_occurrences
def xor(s, list, const):
    list=extract_odd_occurrences(list)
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
            # print(((e ** lis[i]) * list).tolist())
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
    if list==[]:
        print('Or()的list为空')
        return None
    else:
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


def create_list_vp(vp, list):
    if len(list)==1:
        return [vp.id() for i in range(list[0])]
    elif len(list)==2:
        return [[vp.id() for i in range(list[1])] for i in range(list[0])]
    elif len(list)==3:
        return [[[vp.id() for i in range(list[2])] for i in range(list[1])]for i in range(list[0])]
    elif len(list)==4:
        return [[[[vp.id() for i  in range(list[3])] for i in range(list[2])] for i in range(list[1])]for i in range(list[0])]

def create_kong_list(vp, list):
    if vp==[]:
        if len(list)==1:
            return [vp.copy() for i in range(list[0])]
        elif len(list)==2:
            return [[vp.copy() for i in range(list[1])] for i in range(list[0])]
        elif len(list)==3:
            return [[[vp.copy() for i in range(list[2])] for i in range(list[1])]for i in range(list[0])]
        elif len(list)==4:
            return [[[[vp.copy() for i in range(list[3])] for i in range(list[2])] for i in range(list[1])] for i in range(list[0])]
    elif vp==None:
        if len(list)==1:
            return [None for i in range(list[0])]
        elif len(list)==2:
            return [[None for i in range(list[1])] for i in range(list[0])]
        elif len(list)==3:
            return [[[None for i in range(list[2])] for i in range(list[1])]for i in range(list[0])]
        elif len(list)==4:
            return [[[[None for i in range(list[3])] for i in range(list[2])] for i in range(list[1])] for i in range(list[0])]
    else:
        print('create_kong_list输入有误')

    return None


def get_Model_para(M):
    variable_count = M.nof_vars()  # 返回变量数量[[5]]
    # print('变量数量',variable_count)
    # 获取子句数量
    clause_count = M.nof_clauses()
    # print('子句数量',clause_count)
    return variable_count,clause_count




def mojia_le_eq_wt(M, lis, wt):
    len_lis = len(lis)
    lis_wt = [None for _ in range(len_lis)]
    for i in range(len_lis):
        lis_wt[i] = (wt >> i) & 1
    # print(lis_wt)
    for i in range(len_lis - 1, -1, -1):
        # print(i)
        lis_clause = []
        if lis_wt[i] == 0:
            lis_clause.append(-lis[i])
            for j in range(len_lis - 1, i, -1):
                # print(j,end='')
                if lis_wt[j] == 1:
                    lis_clause.append(-lis[j])
                else:
                    lis_clause.append(lis[j])
        if lis_clause != []:
            M.add_clause(lis_clause)
        # print(lis_clause)
    return None


def tozi_add_le_eq(M, vp, lis, wt):
    len_list = len(lis)
    if wt <= 0:
        print('wt<=0,输入错误')
        exit()
    elif wt >= len_list:
        print('wt>=len_list,输入错误')
        exit()

    len_k = math.floor(math.log2(wt)) + 1
    # print('len_k=',len_k)


    #创建常数0
    const_0=vp.id()
    eqc(M,const_0,0)

    # 底层 3合1
    ##创建列表
    nlis = []
    c = len_list // 3
    d = len_list % 3
    for i in range(c):
        nlis.append(lis[3 * i:3 * i + 3])
    if d == 0:
        None
    else:
        nlis.append(lis[3 * c:])

    ##创建加法器
    lis_add = []
    for i in range(c):
        # 2比特加法器
        adder = [vp.id() for j in range(2)]
        lis_add.append(adder)
        ##加法器约束
        ###低位
        xor(M, nlis[i] + [adder[0]], 0)
        ###高位
        M.add_clause([-nlis[i][0], -nlis[i][1], adder[1]])
        M.add_clause([-nlis[i][0], -nlis[i][2], adder[1]])
        M.add_clause([-nlis[i][1], -nlis[i][2], adder[1]])
    ##处理尾巴
    if d == 0:
        None
    elif d == 1:
        adder = [vp.id() for j in range(2)]
        adder = [vp.id(),const_0]
        lis_add.append(adder)
        # eqc(M, adder[1], 0)
        eq(M, [adder[0], nlis[-1][0]])
    elif d == 2:
        adder = [vp.id() for j in range(2)]
        lis_add.append(adder)
        ###低位
        xor(M, nlis[-1] + [adder[0]], 0)
        ###高位
        And(M, nlis[-1], adder[1])
    else:
        print('nlis的尾巴长度不对')
        exit()

    # print('底层3输入集合=', nlis)
    # print('底层3输入集合的加法器lis_add，长度2=',lis_add)

    # 中层 2合1
    # i是当前加法器的长度 加法器长度要进1
    for i in range(2, len_k):
        nlis_add = []
        # 当前加法器的规模
        len_lis_add = len(lis_add)
        c = len_lis_add // 2
        d = len_lis_add % 2
        # 前面的部分两两凑对，合一  c是能凑对的对数
        for j in range(c):
            # 两个输入
            add_a = lis_add[2 * j]
            add_b = lis_add[2 * j + 1]
            # 输出 添加到lis中
            add_s = [vp.id() for k in range(i + 1)]
            nlis_add.append(add_s)
            # 进位 进位最低位赋值0
            add_c =[const_0]+[vp.id() for k in range(i-1)]
            # add_c = [vp.id() for k in range(i)]
            # eqc(M, add_c[0], 0)

            # 加法器约束
            # 进位约束 c[1]...c[i-1]
            for k in range(i - 1):
                # 2个1 进位1
                M.add_clause([-add_a[k], -add_b[k], add_c[k + 1], ])
                M.add_clause([-add_a[k], -add_c[k], add_c[k + 1], ])
                M.add_clause([-add_b[k], -add_c[k], add_c[k + 1], ])
                # 2个0 进位0
                M.add_clause([add_a[k], add_b[k], -add_c[k + 1], ])
                M.add_clause([add_a[k], add_c[k], -add_c[k + 1], ])
                M.add_clause([add_b[k], add_c[k], -add_c[k + 1], ])
            # 最高位s进位约束 s[i+1]=c[i+1]
            # 2个1 进位1
            M.add_clause([-add_a[i - 1], -add_b[i - 1], add_s[i], ])
            M.add_clause([-add_a[i - 1], -add_c[i - 1], add_s[i], ])
            M.add_clause([-add_b[i - 1], -add_c[i - 1], add_s[i], ])
            # 2个0 进位0
            M.add_clause([add_a[i - 1], add_b[i - 1], -add_s[i], ])
            M.add_clause([add_a[i - 1], add_c[i - 1], -add_s[i], ])
            M.add_clause([add_b[i - 1], add_c[i - 1], -add_s[i], ])

            # 输出位约束
            for k in range(i):
                xor(M, [add_a[k], add_b[k], add_c[k], add_s[k], ], 0)
        # 处理最后的尾巴
        if d == 0:
            None
        elif d == 1:

            # const_0 = vp.id()
            # eqc(M, const_0, 0)
            add_s = lis_add[-1].copy()
            add_s.append(const_0)
            nlis_add.append(add_s)
        else:
            print('中间部分的尾巴长度不对')
            exit()
        # 修改变量名，保证循环
        lis_add = nlis_add.copy()
        # print('中层加法器，长度%d='%(i+1),lis_add )
    # 上层加法器，加法器的长度不再增加，
    len_list_add = len(lis_add)
    if len_list_add == 1:
        adder = lis_add[0]
    else:
        adder = lis_add[0]
        for i in range(1, len_list_add):
            adder_b = lis_add[i]
            adder_c =[const_0]+ [vp.id() for k in range(len_k-1)]
            # adder_c = [vp.id() for k in range(len_k)]
            # eqc(M, adder_c[0], 0)
            adder_s = [vp.id() for k in range(len_k)]
            # adder和adder_b加起来 加法器的长度是len_k
            # 约束输出位
            for j in range(len_k):
                xor(M, [adder[j], adder_b[j], adder_c[j], adder_s[j]], 0)
            # 约束进位
            for j in range(len_k - 1):
                # 2个1 进位1
                M.add_clause([-adder[j], -adder_b[j], adder_c[j + 1], ])
                M.add_clause([-adder[j], -adder_c[j], adder_c[j + 1], ])
                M.add_clause([-adder_b[j], -adder_c[j], adder_c[j + 1], ])
                #############################################
                # 2个0 进位0
                # M.add_clause([adder[j], adder_b[j], -adder_c[j + 1], ])
                # M.add_clause([adder[j], adder_c[j], -adder_c[j + 1], ])
                # M.add_clause([adder_b[j], adder_c[j], -adder_c[j + 1], ])

            # 最高位s进位约束 c[i+1]=0    a,b,c最多1个1
            # 2个1 进位1
            j = len_k - 1
            M.add_clause([-adder[j], -adder_b[j], ])
            M.add_clause([-adder[j], -adder_c[j], ])
            M.add_clause([-adder_b[j], -adder_c[j], ])

            adder = adder_s.copy()

    # 最终得到加法器adder,用它和约束k约束。
    mojia_le_eq_wt(M, adder, wt)
    return None
