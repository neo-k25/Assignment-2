# MaxProductOfThree (Codility, Lesson 6: Sorting)
# Find the maximum product of any three different elements of A.

def solution(A):
    # instead of sorting, go through the list once and keep track of
    # the 3 biggest numbers and the 2 smallest numbers
    big = [float("-inf")] * 3     # big[0] is the largest
    small = [float("inf")] * 2    # small[0] is the smallest

    for x in A:
        # update the 3 biggest
        if x > big[0]:
            big = [x, big[0], big[1]]
        elif x > big[1]:
            big = [big[0], x, big[1]]
        elif x > big[2]:
            big = [big[0], big[1], x]

        # update the 2 smallest
        if x < small[0]:
            small = [x, small[0]]
        elif x < small[1]:
            small = [small[0], x]

    # the answer is either the 3 biggest multiplied together,
    # or the 2 smallest (two negatives make a positive) times the biggest
    return max(big[0] * big[1] * big[2], small[0] * small[1] * big[0])


if __name__ == "__main__":
    print(solution([-3, 1, 2, -2, 5, 6]))   # 60
    print(solution([-5, -6, 1, 2, 3]))      # 90
    print(solution([-1, -2, -3]))           # -6
