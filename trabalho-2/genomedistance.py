def merge_count(arr : list, low : int, q : int, high : int) -> tuple:
    L = arr[low:q+1]
    R = arr[q+1:high+1]
    nl, nr = len(L), len(R)

    m, n, o = 0,0,low
    inv = 0
    comps = 0

    while (m<nl and n<nr):
        comps+=1
        if(L[m]<=R[n]):
            arr[o] = L[m]
            m+=1
        else:
            arr[o] = R[n]
            n+=1
            inv+= nl-m
        o+=1
    while (m<nl):
        arr[o] = L[m]
        m+=1
        o+=1
    while (n<nr):
        arr[o] = R[n]
        n+=1
        o+=1
    return inv,comps

def sort_count(arr : list, low : int, high : int) -> tuple:
    if(low>=high): return 0,0

    q = low+(high-low)//2
    inv_l, comp_l = sort_count(arr, low, q)
    inv_r, comp_r = sort_count(arr, q+1, high)
    inv_m, comp_m = merge_count(arr, low, q, high)
    return inv_l + inv_r + inv_m, comp_l + comp_m + comp_r