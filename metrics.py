import numpy as np
def levenshtein_distance_recursive(str1, str2):
    if str1=="":
        return len(str2)
    if str2=="":
        return len(str1)
    same = (str1[0] != str2[0])
    return min(levenshtein_distance_recursive(str1[1:], str2[1:])+same, levenshtein_distance_recursive(str1[1:], str2)+1, levenshtein_distance_recursive(str1, str2[1:])+1)

def levenshtein_distance_DP(str1, str2):
    m=len(str1)+1
    n=len(str2)+1
    mat = [[0 if i1!=0 else i2 for i1 in range(n)] for i2 in range(m)]
    for i in range(1, n):
        mat[0][i] = i
    for j in range(1, n):
        for i in range(1, m):
            quant = (str1[i - 1] != str2[j - 1])
            mat[i][j] = min(mat[i - 1][j] + 1, mat[i][j - 1] + 1, mat[i - 1][j - 1] + quant)
    return mat[m - 1][n - 1]