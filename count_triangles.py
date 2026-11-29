# CountTriangles (Codility, Lesson 15: Caterpillar Method)
# Count the triplets (P, Q, R) with P < Q < R that can form a triangle.

def solution(A):
    A = sorted(A)
    n = len(A)
    count = 0

    # in sorted order, the triplet A[i] <= A[j] <= A[k] is a triangle
    # exactly when A[i] + A[j] > A[k]  (the other two rules hold automatically)
    for i in range(n - 2):
        k = i + 2
        for j in range(i + 1, n - 1):
            # k must always be to the right of j
            if k < j + 1:
                k = j + 1
            # push k forward while the triangle rule still holds.
            # k never goes back, so the whole thing is O(N^2)
            while k < n and A[i] + A[j] > A[k]:
                k += 1
            # every index from j+1 up to k-1 works as the third side
            count += k - j - 1

    return count


if __name__ == "__main__":
    print(solution([10, 2, 5, 1, 8, 12]))   # 4
    print(solution([1, 1, 1]))              # 1
    print(solution([1, 2, 3]))              # 0
