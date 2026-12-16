def interpolation_search(A, K):
    i, j = 0, len(A) - 1
    while i <= j and A[i] <= K <= A[j]:
        if A[i] == A[j]:
            if A[i] == K:
                return i
            return -1
        mid = i + (j - i) * (K - A[i]) // (A[j] - A[i])
        if A[mid] == K:
            return mid
        elif A[mid] < K:
            i = mid + 1
        else:
            j = mid - 1
    return -1

# Pengujian 
P = [12, 19, 27, 33, 41, 48, 56, 62, 70, 77, 85, 93]
Q = [2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 2048]

print("Cari K_P = 12 di P -> indeks:", interpolation_search(P, 12)) 
print("Cari K_Q = 6 di Q  -> indeks:", interpolation_search(Q, 6))  
print("Cari K = 50 di P   -> indeks:", interpolation_search(P, 50))