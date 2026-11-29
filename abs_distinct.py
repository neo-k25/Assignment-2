# AbsDistinct (Codility, Lesson 15: Caterpillar Method)
# A is sorted in non-decreasing order. Count the distinct absolute values.

def solution(A):
    left = 0
    right = len(A) - 1
    count = 0

    while left <= right:
        # the biggest absolute value is always at one of the two ends
        biggest = max(abs(A[left]), abs(A[right]))
        count += 1

        # skip every number on either side that has this same absolute value
        while left <= right and abs(A[left]) == biggest:
            left += 1
        while left <= right and abs(A[right]) == biggest:
            right -= 1

    return count


if __name__ == "__main__":
    print(solution([-5, -3, -1, 0, 3, 6]))   # 5
    print(solution([-2, -2, 2, 2]))          # 1
    print(solution([0]))                     # 1
