import numpy as np
def levenshtein_distance_recursive(str1, str2):
    if str1=="":
        return len(str2)
    if str2=="":
        return len(str1)
    same = (str1[0] != str2[0])
    return min(levenshtein_distance_recursive(str1[1:], str2[1:])+same, levenshtein_distance_recursive(str1[1:], str2)+1, levenshtein_distance_recursive(str1, str2[1:])+1)

def levenshtein_distance_DP(str1,str2):
    """complete this function"""
    pass
