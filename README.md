# Codility Practice Problems (Assignment 2)

Python solutions for five Codility problems (Lessons 6, 14 and 15).

| # | Problem | Lesson | File | Idea | Time |
|---|---------|--------|------|------|------|
| 1 | [MinAbsSumOfTwo](https://app.codility.com/programmers/lessons/15-caterpillar_method/min_abs_sum_of_two/) | 15 Caterpillar Method | `min_abs_sum_of_two.py` | Sort, then two pointers from both ends | O(N log N) |
| 2 | [AbsDistinct](https://app.codility.com/programmers/lessons/15-caterpillar_method/abs_distinct/) | 15 Caterpillar Method | `abs_distinct.py` | Two pointers, skip equal absolute values | O(N) |
| 3 | [MaxProductOfThree](https://app.codility.com/programmers/lessons/6-sorting/max_product_of_three/) | 6 Sorting | `max_product_of_three.py` | One pass tracking 3 biggest and 2 smallest | O(N) |
| 4 | [MinMaxDivision](https://app.codility.com/programmers/lessons/14-binary_search_algorithm/min_max_division/) | 14 Binary Search | `min_max_division.py` | Binary search on the answer with a greedy check | O(N log S) |
| 5 | [CountTriangles](https://app.codility.com/programmers/lessons/15-caterpillar_method/count_triangles/) | 15 Caterpillar Method | `count_triangles.py` | Sort, fix two sides, move a third pointer forward | O(N^2) |

## Running

Each file has a `solution(...)` function (the format Codility uses) and a few examples at the bottom:

```
python min_abs_sum_of_two.py
```

## Pseudocode

Photos of my handwritten pseudocode are in the `pseudocode/` folder, one per problem.
