# MinMaxDivision (Codility, Lesson 14: Binary Search)
# Split A into K blocks (consecutive, some may be empty) so that the
# largest block sum is as small as possible. Return that smallest largest sum.

def can_split(A, K, limit):
    # greedy check: can we fit A into at most K blocks where no block sum is above limit?
    blocks = 1
    current = 0
    for x in A:
        if current + x > limit:
            # this number doesn't fit, start a new block
            blocks += 1
            current = x
            if blocks > K:
                return False
        else:
            current += x
    return True


def solution(K, M, A):
    # the answer is at least the biggest single number
    # and at most the sum of everything (all in one block)
    low = max(A)
    high = sum(A)

    # binary search on the answer
    while low < high:
        mid = (low + high) // 2
        if can_split(A, K, mid):
            high = mid        # mid works, try something smaller
        else:
            low = mid + 1     # mid is too small

    return low


if __name__ == "__main__":
    print(solution(3, 5, [2, 1, 5, 1, 2, 2, 2]))   # 6
    print(solution(1, 5, [2, 1, 5]))               # 8
    print(solution(4, 5, [2, 1, 5]))               # 5
