# MinAbsSumOfTwo (Codility, Lesson 15: Caterpillar Method)
# Find the minimum of |A[p] + A[q]| over all pairs 0 <= p <= q < N
# (p and q are allowed to be the same index).

def solution(A):
    # sort so the smallest numbers are on the left and the biggest on the right
    A = sorted(A)

    # two pointers, one at each end
    left = 0
    right = len(A) - 1
    best = abs(A[left] + A[right])

    # left <= right so a number can be paired with itself
    while left <= right:
        total = A[left] + A[right]
        best = min(best, abs(total))

        if total < 0:
            # sum is too negative, a bigger left number will bring it closer to 0
            left += 1
        elif total > 0:
            # sum is too positive, a smaller right number will bring it closer to 0
            right -= 1
        else:
            # can't do better than 0
            return 0

    return best


if __name__ == "__main__":
    print(solution([1, 4, -3]))        # 1
    print(solution([-8, 4, 5, -10, 3]))  # 3
    print(solution([7]))               # 14
